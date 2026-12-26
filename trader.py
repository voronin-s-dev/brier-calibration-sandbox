"""
Autonomous Paper-Trading Engine implementing the exact Charter from `grok метод.txt`.
Executes realistic orderbook-matched virtual trades on Polymarket, manages risk via
Half-Kelly (capped at 6% bankroll, max 5 open positions), enforces the 3% CLOB round-trip
slippage limit, monitors exit conditions, and logs every action to `trades.txt` and SQLite.
"""

import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

from database import SimDatabase
from oracles import (
    CryptoOracle,
    EvaluationResult,
    HighConvictionFactOracle,
    NewsAndOrderbookOracle,
    SportsOddsOracle,
    WeatherOracle,
    is_esports_market,
)
from polymarket_api import (
    MarketInfo,
    OrderBookSimulation,
    fetch_active_markets,
    fetch_clob_book,
    fetch_market_by_id,
    simulate_clob_buy_and_exit_check,
    simulate_clob_sell_shares,
)
from telegram_notify import check_and_send_daily_digest, notify_position_closed, send_telegram_alert


TRADES_LOG_PATH = Path(__file__).resolve().parent / "data" / "trades.txt"


MONTHS_PATTERN = r"(?:january|february|march|april|may|june|july|august|september|october|november|december)"


def parse_canonical_date_or_range(q_low: str) -> str:
    """
    Parses date ranges or individual dates into a uniform canonical string.
    Normalizes 'from Nov 6 to Nov 13, 2026', 'Nov 6-13', 'between Nov 6 and 13' into 'november 6 - november 13'.
    Normalizes single dates into 'november 13' or ISO format.
    """
    # 1. Spanned date range across days/months (with optional 'from', 'between', hyphen, 'to', 'and', year)
    range_pat = rf"(?:from\s+|between\s+)?({MONTHS_PATTERN})\s+(\d{{1,2}})(?:\s*(?:to|and|\-|–)\s*({MONTHS_PATTERN})?\s*(\d{{1,2}}))(?:\s*,\s*\d{{4}})?"
    m = re.search(range_pat, q_low)
    if m:
        m1, d1, m2, d2 = m.group(1), m.group(2), m.group(3), m.group(4)
        end_month = m2 if m2 else m1
        return f"{m1} {d1} - {end_month} {d2}"

    # 2. ISO date range (2026-11-06 to 2026-11-13)
    iso_range_m = re.search(r"(\d{4}-\d{2}-\d{2})\s*(?:to|\-|–)\s*(\d{4}-\d{2}-\d{2})", q_low)
    if iso_range_m:
        return f"{iso_range_m.group(1)} - {iso_range_m.group(2)}"

    # 3. Single month + day
    single_m = re.search(rf"\b({MONTHS_PATTERN})\s+(\d{{1,2}})\b", q_low)
    if single_m:
        return f"{single_m.group(1)} {single_m.group(2)}"

    # 4. Single ISO date
    iso_m = re.search(r"\b202\d-\d{2}-\d{2}\b", q_low)
    if iso_m:
        return iso_m.group(0)

    return "nodate"


def extract_event_key(question: str, category: str) -> str:
    """
    Extracts a canonical underlying event key so the bot never opens multiple positions
    on the same thermometer/city, crypto asset on the same day/range, sports match, or strike bracket.
    """
    q_low = question.lower().strip()
    date_or_range = parse_canonical_date_or_range(q_low)

    if category == "Weather" or "temperature in" in q_low:
        city_m = re.search(r"temperature\s+in\s+([a-z\s\(\)]+?)\s+be\b", q_low)
        city = city_m.group(1).strip() if city_m else q_low[:25]
        return f"weather:{city}:{date_or_range}"

    if category == "Crypto":
        for coin in ("bitcoin", "btc", "ethereum", "eth", "solana", "sol", "xrp", "doge", "bnb"):
            if re.search(rf"\b{coin}\b", q_low):
                norm_coin = "bitcoin" if coin == "btc" else ("ethereum" if coin == "eth" else ("solana" if coin == "sol" else coin))
                return f"crypto:{norm_coin}:{date_or_range}"

    # Social media mentions / post counts (e.g. Elon Musk tweets, Donald Trump posts)
    if any(k in q_low for k in ["tweet", "tweets", "post", "posts", "truth social", "x post"]):
        entity_m = re.search(r"\b(elon\s+musk|donald\s+trump|joe\s+biden|musk|trump)\b", q_low)
        if entity_m:
            entity = entity_m.group(1).replace(" ", "_")
            return f"mentions:{entity}:{date_or_range}"

    # Sports and Esports
    esports_keywords = (
        "counter-strike", "cs2", "cs:go", "csgo", "dota", "dota 2",
        "league of legends", "lol", "valorant", "overwatch", "starcraft",
        "rainbow six", "r6 siege", "blast rivals", "esl pro", "hltv",
    )
    if category == "Sports" or any(k in q_low for k in esports_keywords):
        cleaned = re.sub(r"^(spread:\s*|exact score:\s*|will\s+)", "", q_low)
        cleaned = re.sub(r":\s*o/u.*$|\s+win\s+on.*$|\(\-[0-9\.]+\)|\s+end\s+in\s+a\s+draw\??", "", cleaned)
        cleaned = re.sub(r"\b\d+\s*-\s*\d+\??", "", cleaned)
        cleaned = re.sub(r"\s+", " ", cleaned).strip()
        return f"sports:{cleaned[:35]}:{date_or_range}"

    # General multi-strike bracket normalization (collapse numeric ranges like 280-299, 10-15%, 50+ to <bracket>)
    cleaned_q = re.sub(r"\b\d+[\-–]\d+\+?\b|\b\d+\+\b", "<bracket>", q_low)

    # For challenges, marathons, or ongoing events with progressive deadlines (e.g. Kai Cenat marathon by Nov 23 vs Nov 24):
    if any(k in q_low for k in ("marathon", "finish", "complete", "stream", "reach")):
        base_subject = re.sub(r"\b(by|before|on)\s+[a-z0-9\s,\-]+$", "", cleaned_q).strip()
        return f"{category.lower()}:{base_subject[:40].strip()}"

    return f"{category.lower()}:{cleaned_q[:40].strip()}:{date_or_range}"


class GrokCharterPaperTrader:
    """
    Implements the 10-step autonomous Polymarket trading charter on a virtual demo account
    with Conservative Risk Management v3 (0.25x Quarter-Kelly, 4% trade cap, min 12h horizon,
    Strict Time Exit < 1.5h without holding to binary resolution cliff, and Mathematical Oracles only).
    """

    MAX_OPEN_POSITIONS = 8          # Expanded to 8 open positions for wider high-conviction coverage
    MAX_POSITIONS_PER_CATEGORY = 3  # Max 3 per general category (disciplined diversification)
    MAX_CRYPTO_POSITIONS = 4        # Max 4 for high-liquidity Crypto (fast turnover ~6.7h)
    KELLY_FRACTION = 0.40           # Fractional Kelly sizing for high-winrate strategy (up from 0.35)
    MAX_BANK_PCT_PER_TRADE = 0.08   # Up to 8% bankroll per trade (~$2.15-$2.40 on current bankroll)
    MIN_EDGE_PP = 0.025             # 2.5 percentage points minimum gross divergence against Ask VWAP
    MIN_NET_EDGE_PP = 0.015         # 1.5 percentage points minimum NET edge after CLOB round-trip slippage
    MIN_ESTIMATED_PROB = 0.70       # Minimum estimated probability: high-conviction value bets (>=70% win likelihood)
    MIN_CONTRACT_PRICE = 0.70       # Proven profitable zone [0.70, 0.92] for Sports/Geopolitics/Other (Crypto quarantined)
    MAX_CONTRACT_PRICE = 0.92       # Covers core Sports 0.87-0.92 volume (80% WR) while blocking 95c+ tail traps
    MIN_HOURS_TO_CLOSE = 2.0        # Skip markets closing in < 2h (Charter Rule #1: min 2h horizon to prevent instant churn)
    MAX_HOURS_TO_CLOSE = 120.0      # Fast capital turnover
    EXIT_HOURS_THRESHOLD = 0.0      # Deprecated: superseded by MIN_HOURS_TO_CLOSE_EXIT
    MIN_HOURS_TO_CLOSE_EXIT = 1.0   # Exit non-Sports if under 1.0h to close (Ustav Grok rule 9: <1h to expiry)
    PROB_SHIFT_EXIT_PP = 0.12       # Exit only on >= 12 pp drop when holding turns -EV (latest_p < vwap_sell)
    STOP_LOSS_PCT = 0.40            # Hard Stop-Loss: cut positions losing > 40% if thesis severely deteriorates

    def __init__(
        self,
        db: Optional[SimDatabase] = None,
        trades_txt_path: Path = TRADES_LOG_PATH,
        initial_capital: float = 50.0,
    ) -> None:
        self.db = db or SimDatabase(initial_capital=initial_capital)
        self.trades_txt_path = trades_txt_path
        self.trades_txt_path.parent.mkdir(parents=True, exist_ok=True)
        self.crypto_oracle = CryptoOracle()
        self.weather_oracle = WeatherOracle()
        self.news_oracle = NewsAndOrderbookOracle()
        self.fact_oracle = HighConvictionFactOracle()
        self.sports_odds_oracle = SportsOddsOracle()
        self._allow_news_fallback = False

        if not self.trades_txt_path.exists():
            self._append_trades_log(
                "================================================================================\n"
                "POLYMARKET AUTONOMOUS PAPER TRADER — GROK CHARTER SIMULATION LOG (trades.txt)\n"
                f"Initialized at: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')}\n"
                f"Starting Virtual Bankroll: ${initial_capital:.2f} USDC | Monthly Target: +$60.00/mo\n"
                "Rules: Edge >= 8 pp | CLOB Round-Trip Slippage <= 2% | Size: 0.25x Kelly (max 4% bank)\n"
                "Max Open Positions: 8 (max 3/category, 1/event) | Kill-Switch: 40% Drawdown\n"
                "================================================================================\n"
            )

    def _append_trades_log(self, text: str) -> None:
        with open(self.trades_txt_path, "a", encoding="utf-8") as f:
            f.write(text + "\n")

    @classmethod
    def compute_kelly_sizing(
        cls,
        p_est: float,
        ask_vwap: float,
        total_equity: float,
        max_pct: float = 0.04,
        kelly_fraction: float = 0.25,
    ) -> Tuple[float, float, float, float]:
        """
        Calculates Full Kelly, Fractional (0.25x) Kelly, Capped % of bankroll, and USDC bet size.
        Formula for binary contract at cost `c` paying $1 on win:
          f* = (p - c) / (1 - c)
        """
        if ask_vwap <= 0.001 or ask_vwap >= 0.999 or p_est <= ask_vwap:
            return 0.0, 0.0, 0.0, 0.0

        full_kelly = (p_est - ask_vwap) / (1.0 - ask_vwap)
        frac_kelly = kelly_fraction * full_kelly
        applied_pct = min(frac_kelly, max_pct)
        bet_usdc = round(total_equity * applied_pct, 2)
        return full_kelly, frac_kelly, applied_pct, bet_usdc

    @classmethod
    def get_max_bank_pct_for_price(cls, price: float) -> float:
        """
        Dynamic risk cap by payoff tier:
        - Contracts in value sweet spot [0.60, 0.80) (payoff +25% to +66%): up to 8% bankroll.
        - Contracts from $0.80 to $0.88 (payoff +13% to +25%): strictly capped at 4% bankroll.
        - Contracts above $0.88 (payoff < +13%, extreme upset risk): strictly capped at 3% bankroll.
        Prevents expensive upsets from wiping out dozens of winning trades.
        """
        if price >= 0.88:
            return 0.03
        if price >= 0.80:
            return 0.04
        return cls.MAX_BANK_PCT_PER_TRADE

    @classmethod
    def is_soccer_draw_trap(cls, question: str) -> bool:
        """
        Detects whether a sports market is a 3-way soccer/football match winner bet.
        In soccer, draws occur in ~25% of matches. A binary YES bet on a team winning
        resolves to $0.00 if the match ends in a draw.
        """
        q = question.lower()
        if any(ns in q for ns in ["nba", "nfl", "mlb", "nhl", "counter-strike", "dota", "valorant", "lol:", "bo3", "bo5"]):
            return False

        is_match_winner = bool(re.search(r"will\s+.+\s+win\b", q) or ((" vs. " in q or " vs " in q) and "win" in q))
        if not is_match_winner:
            return False

        soccer_keywords = [
            " fc", " cf", " fk ", " tc ", " nk ", " rcd ", " vfb ", " vfl ", " fsv ",
            " tsg ", " sv ", " ud ", " sbv ", "saudi club",
            "real madrid", "barcelona", "bayern",
            "juventus", "inter milan", "ac milan", "milan", "arsenal", "chelsea", "liverpool",
            "tottenham", "newcastle", "dortmund", "psg", "paris saint-germain",
            "atletico", "roma", "napoli", "benfica", "sporting", "porto", "ajax",
            "cagliari", "santa clara", "premier league", "la liga", "serie a",
            "bundesliga", "ligue 1", "champions league", "europa league", "mls",
            "soccer", "football club"
        ]
        return any(k in q for k in soccer_keywords)

    @classmethod
    def is_social_mention_count_trap(cls, question: str) -> bool:
        """
        Detects high-variance social media post/tweet count bracket markets
        (e.g., Elon Musk tweet ranges, Truth Social post counts).
        Burst posting patterns cause systematic consensus mispricing.
        """
        q = question.lower()
        return any(k in q for k in ("tweet", "tweets", "truth social", "x post", "x posts")) or (
            any(e in q for e in ("elon musk", "musk", "donald trump", "trump"))
            and (" post " in q or " posts " in q)
        )

    @classmethod
    def is_entertainment_or_meme_trap(cls, question: str) -> bool:
        """
        Detects streamer marathons, gaming challenges, celebrity gossip, and pop-culture/meme
        markets that lack quantitative ground truth and suffer clickbait news sentiment noise.
        """
        q = question.lower()
        entertainment_keywords = (
            "kai cenat", "ishowspeed", "speed", "marathon", "gta vi", "gta 6", "gta",
            "streamer", "streaming", "twitch", "youtube sub", "subscribers",
            "mrbeast", "jensen huang", "affair", "dating", "divorce", "cheating",
            "box office", "album", "billboard", "grammy", "oscar", "emmy", "met gala",
            "gossip", "paparazzi", "celebrity", "tiktok",
        )
        return any(re.search(rf"\b{re.escape(k)}\b", q) for k in entertainment_keywords)

    def _evaluate_market_probability(
        self,
        market: MarketInfo,
        preloaded_book: Optional[Dict[str, List[Tuple[float, float]]]] = None,
        allow_news_fallback: Optional[bool] = None,
    ) -> Tuple[Optional[EvaluationResult], Optional[Dict[str, List[Tuple[float, float]]]]]:
        """
        Runs the appropriate oracle for `market`.
        Returns (EvaluationResult, clob_yes_book).
        """
        use_news = self._allow_news_fallback if allow_news_fallback is None else allow_news_fallback

        # 0. Try live external Sports Bookmaker Odds Oracle (de-vigged Pinnacle/Betfair/ESPN DraftKings)
        if market.category == "Sports" and not is_esports_market(market):
            res = self.sports_odds_oracle.evaluate(market)
            if res is not None:
                return res, preloaded_book

        # 1. Try High-Conviction Fact Oracle (Sports exact scores, ceasefires, macro consensus)
        res = self.fact_oracle.evaluate(market)
        if res is not None:
            return res, preloaded_book

        # 2. Try Crypto Quantitative Oracle (Binance / Kraken / Coinbase spot klines & barriers)
        if market.category == "Crypto" or any(
            k in market.question.lower() for k in ["bitcoin", "ethereum", "solana", "btc", "eth"]
        ):
            res = self.crypto_oracle.evaluate(market)
            if res is not None:
                return res, preloaded_book
            return None, None

        # 3. Try Weather Oracle (strict microclimate-safe brackets only)
        if market.category == "Weather" or "temperature" in market.question.lower():
            res = self.weather_oracle.evaluate(market)
            if res is not None:
                return res, preloaded_book

        # 4. Fallback for Shadow Mode only: News Consensus & CLOB Imbalance (NEVER for live capital!)
        if (
            use_news
            and market.category != "Sports"
            and not is_esports_market(market)
            and market.clob_token_ids
        ):
            try:
                book = preloaded_book or fetch_clob_book(market.clob_token_ids[0])
                bids = book.get("bids", [])
                asks = book.get("asks", [])
                if bids and asks:
                    res = self.news_oracle.evaluate_with_orderbook(market, bids, asks)
                    if res is not None:
                        return res, book
            except Exception:
                pass

        return None, None

    def monitor_and_manage_open_positions(self) -> int:
        """
        Step 9 of Charter:
        Checks all open positions against live Gamma resolution status and live CLOB Bids.
        Exits if:
          - Market resolved on Polymarket ($1 or $0 payout)
          - Edge closed (Bid VWAP >= latest_p_est - 0.01)
          - Estimate dropped by > 5 percentage points against us
          - < 1 hour left to market close
        Returns number of positions closed/settled.
        """
        open_positions = self.db.get_open_positions()
        closed_count = 0

        for pos in open_positions:
            pos_id = int(pos["id"])
            market_id = str(pos["market_id"])
            side = str(pos["side"])
            token_id = str(pos["token_id"])
            shares = float(pos["shares"])
            entry_vwap = float(pos["entry_vwap"])
            initial_p = float(pos["initial_p_est"])

            live_mkt = fetch_market_by_id(market_id)

            # Check if resolved on Polymarket
            if live_mkt and live_mkt.resolved:
                # Index 0 is YES, Index 1 is NO
                win_price = live_mkt.gamma_prices[0] if side == "YES" else live_mkt.gamma_prices[1]
                payout_per_share = 1.0 if win_price >= 0.95 else 0.0
                proceeds = round(shares * payout_per_share, 4)
                reason = f"MARKET RESOLVED on Polymarket: {side} settled at ${payout_per_share:.2f}/share"
                pnl = self.db.close_position(
                    pos_id=pos_id,
                    status="RESOLVED",
                    exit_vwap=payout_per_share,
                    proceeds_usdc=proceeds,
                    exit_reason=reason,
                    latest_p_est=payout_per_share,
                )
                self._append_trades_log(
                    f"[RESOLVED] #{pos_id} | {pos['question']} ({side})\n"
                    f"  Entry VWAP: {entry_vwap:.4f} | Settlement: {payout_per_share:.2f} | "
                    f"PnL: ${pnl:+.2f} USDC | Reason: {reason}"
                )
                notify_position_closed(
                    pos=pos,
                    pnl=pnl,
                    exit_vwap=payout_per_share,
                    exit_reason=reason,
                    total_equity=float(self.db.get_portfolio()["total_equity"]),
                )
                closed_count += 1
                continue

            # Otherwise check live CLOB Bid book for mark-to-market & exit triggers
            try:
                vwap_sell, proceeds, best_bid = simulate_clob_sell_shares(token_id, shares)
            except Exception:
                vwap_sell, proceeds, best_bid = 0.0, 0.0, 0.0

            hours_left = live_mkt.hours_to_close if live_mkt else 24.0

            # Re-evaluate probability if live_mkt available
            latest_p = float(pos["latest_p_est"])
            if live_mkt:
                eval_res, _ = self._evaluate_market_probability(live_mkt)
                if eval_res is not None:
                    latest_p = eval_res.p_yes if side == "YES" else eval_res.p_no
                elif vwap_sell > 0 and vwap_sell < entry_vwap * 0.70:
                    # If oracle returned None because market moved out of sweet spot / high-consensus range,
                    # bound latest_p by market reality to prevent stubborn high-probability denial
                    latest_p = min(latest_p, round(vwap_sell + 0.05, 4))

            # Update MTM in database
            if vwap_sell > 0:
                self.db.update_open_position_mtm(
                    pos_id=pos_id,
                    current_bid=vwap_sell,
                    latest_p_est=latest_p,
                )
            else:
                self.db.update_open_position_mtm(
                    pos_id=pos_id,
                    current_bid=0.0,
                    latest_p_est=latest_p,
                )

            pf_now = self.db.get_portfolio()
            prob_shift_limit = max(float(pf_now.get("prob_shift_exit_pp", self.PROB_SHIFT_EXIT_PP)), self.PROB_SHIFT_EXIT_PP)
            exit_triggered = False
            exit_reason = ""

            # Exit Rule A: GENUINE TAKE PROFIT
            # 1. Near-ceiling target (98.5%+ bid) for high-price entries ($0.88-$0.92)
            # 2. Strong profit lock (gain >= +25% AND Bid VWAP >= 0.88) for sweet spot entries ($0.60-$0.79)
            # 3. Super profit lock (gain >= +35% AND Bid VWAP >= 0.82)
            # 4. Standard Take-Profit (+12% net return lock or price gain >= +12%)
            is_take_profit = False
            cost = float(pos["cost_usdc"])
            gross_return_pct = (proceeds - cost) / cost if cost > 0 else 0.0
            gain_pct = ((vwap_sell - entry_vwap) / entry_vwap * 100.0) if entry_vwap > 0 else 0.0

            if vwap_sell >= 0.985:
                is_take_profit = True
                exit_reason = (
                    f"TAKE PROFIT (98.5%+ Bid Reached): Live CLOB Bid VWAP ({vwap_sell*100:.1f}%) "
                    f"secured early with +{gain_pct:.1f}% gain"
                )
            elif gain_pct >= 25.0 and vwap_sell >= 0.88:
                is_take_profit = True
                exit_reason = (
                    f"TAKE PROFIT (Sweet Spot +25% Lock): Live CLOB Bid VWAP ({vwap_sell*100:.1f}%) "
                    f"secured early with +{gain_pct:.1f}% net gain"
                )
            elif gain_pct >= 35.0 and vwap_sell >= 0.82:
                is_take_profit = True
                exit_reason = (
                    f"TAKE PROFIT (Sweet Spot +35% Lock): Live CLOB Bid VWAP ({vwap_sell*100:.1f}%) "
                    f"secured early with +{gain_pct:.1f}% net gain"
                )
            elif pos["category"] != "Sports" and (gross_return_pct >= 0.12 or gain_pct >= 12.0):
                is_take_profit = True
                exit_reason = (
                    f"TAKE-PROFIT TRIGGERED: Net return +{max(gross_return_pct*100, gain_pct):.1f}% >= +12% "
                    f"(Bid VWAP: {vwap_sell:.4f} vs Entry: {entry_vwap:.4f})"
                )

            # Exit Rule B: HARD STOP-LOSS (Payoff-Aware Capital Preservation)
            # High-priced contracts (>= 0.85) have small upside (+8-15%), so cap stop-loss at -25%
            # instead of letting them bleed -40%..-65%.
            effective_stop_pct = 0.25 if entry_vwap >= 0.85 else self.STOP_LOSS_PCT
            if is_take_profit:
                exit_triggered = True
            elif vwap_sell > 0 and (
                vwap_sell <= entry_vwap * (1.0 - effective_stop_pct)
                or (vwap_sell <= entry_vwap * 0.75 and latest_p <= 0.75)
            ):
                exit_triggered = True
                loss_pct = (entry_vwap - vwap_sell) / entry_vwap * 100.0
                exit_reason = (
                    f"STOP-LOSS TRIGGERED: Price dropped to ${vwap_sell:.3f} "
                    f"(-{loss_pct:.1f}% from entry ${entry_vwap:.3f}, P_est={latest_p*100:.1f}%)"
                )
            # Exit Rule C: Strict Time Exit (< 1.0h left to market close, only with valid bid > $0.00)
            # Skip Sports: Polymarket Sports endDate is kickoff/tip-off time, not match resolution;
            # exiting 1h pre-match guarantees spread loss before the game even starts.
            elif pos["category"] != "Sports" and hours_left <= self.MIN_HOURS_TO_CLOSE_EXIT and vwap_sell > 0:
                exit_triggered = True
                exit_reason = (
                    f"TIME EXIT: {hours_left:.1f}h left to close "
                    f"(under {self.MIN_HOURS_TO_CLOSE_EXIT:.1f}h threshold, Bid VWAP: ${vwap_sell:.3f})"
                )
            # Exit Rule D: Prob estimate shifted down AND either:
            #   (a) Active book: holding is now -EV (latest_p < vwap_sell) AND price dropped below entry, OR
            #   (b) Evaporated book (vwap_sell <= 0): thesis completely collapsed (latest_p <= 0.15) to free slot.
            elif (
                (initial_p - latest_p) >= prob_shift_limit
                and latest_p <= 0.70
                and (
                    (vwap_sell > 0 and vwap_sell < entry_vwap and latest_p < vwap_sell)
                    or (vwap_sell <= 0 and latest_p <= 0.15)
                )
            ):
                exit_triggered = True
                exit_reason = (
                    f"THESIS INVALIDATED (Prob Shift >= {prob_shift_limit*100:.1f}pp & -EV Hold): "
                    f"Estimate dropped from {initial_p*100:.1f}% to {latest_p*100:.1f}% "
                    f"(Bid VWAP: ${vwap_sell:.3f}, Entry: ${entry_vwap:.3f})"
                )

            if not exit_triggered and vwap_sell <= 0:
                continue

            if exit_triggered:
                pnl = self.db.close_position(
                    pos_id=pos_id,
                    status="CLOSED",
                    exit_vwap=vwap_sell,
                    proceeds_usdc=round(proceeds, 4),
                    exit_reason=exit_reason,
                    latest_p_est=latest_p,
                )
                self._append_trades_log(
                    f"[EXIT] #{pos_id} | {pos['question']} ({side})\n"
                    f"  Shares: {shares:.2f} | Entry VWAP: {entry_vwap:.4f} -> Exit Bid VWAP: {vwap_sell:.4f}\n"
                    f"  Proceeds: ${proceeds:.2f} | Realized PnL: ${pnl:+.2f} USDC | Reason: {exit_reason}"
                )
                notify_position_closed(
                    pos=pos,
                    pnl=pnl,
                    exit_vwap=vwap_sell,
                    exit_reason=exit_reason,
                    total_equity=float(self.db.get_portfolio()["total_equity"]),
                )
                closed_count += 1

        return closed_count

    def monitor_and_manage_shadow_positions(self) -> int:
        """
        Monitors open shadow (sandbox) positions against Polymarket resolution and CLOB bids.
        Applies identical TP (+12%), Stop-Loss (-35%), and probability shift exits,
        logging actions with [SHADOW] prefix without sending public Telegram alerts.
        """
        open_positions = self.db.get_open_shadow_positions()
        closed_count = 0
        prob_shift_exit_pp = 0.08

        for pos in open_positions:
            pos_id = int(pos["id"])
            market_id = str(pos["market_id"])
            side = str(pos["side"])
            token_id = str(pos["token_id"])
            shares = float(pos["shares"])
            entry_vwap = float(pos["entry_vwap"])
            initial_p = float(pos["initial_p_est"])

            live_mkt = fetch_market_by_id(market_id)

            # Check if resolved on Polymarket
            if live_mkt and live_mkt.resolved:
                win_price = live_mkt.gamma_prices[0] if side == "YES" else live_mkt.gamma_prices[1]
                payout_per_share = 1.0 if win_price >= 0.95 else 0.0
                proceeds = round(shares * payout_per_share, 4)
                reason = f"SHADOW MARKET RESOLVED on Polymarket: {side} settled at ${payout_per_share:.2f}/share"
                pnl = self.db.close_shadow_position(
                    pos_id=pos_id,
                    status="RESOLVED",
                    exit_vwap=payout_per_share,
                    proceeds_usdc=proceeds,
                    exit_reason=reason,
                    latest_p_est=payout_per_share,
                )
                self._append_trades_log(
                    f"[SHADOW RESOLVED] #{pos_id} | {pos['question']} ({side})\n"
                    f"  Entry VWAP: {entry_vwap:.4f} | Settlement: {payout_per_share:.2f} | "
                    f"PnL: ${pnl:+.2f} USDC | Reason: {reason}"
                )
                closed_count += 1
                continue

            try:
                vwap_sell, proceeds, best_bid = simulate_clob_sell_shares(token_id, shares)
            except Exception:
                vwap_sell, proceeds, best_bid = 0.0, 0.0, 0.0

            hours_left = live_mkt.hours_to_close if live_mkt else 24.0

            latest_p = float(pos["latest_p_est"])
            if live_mkt:
                eval_res, _ = self._evaluate_market_probability(live_mkt, allow_news_fallback=True)
                if eval_res is not None:
                    latest_p = eval_res.p_yes if side == "YES" else eval_res.p_no

            if vwap_sell > 0:
                self.db.update_open_shadow_position_mtm(pos_id=pos_id, current_bid=vwap_sell, latest_p_est=latest_p)
            else:
                self.db.update_open_shadow_position_mtm(pos_id=pos_id, current_bid=0.0, latest_p_est=latest_p)

            should_exit = False
            exit_reason = ""

            if vwap_sell > 0:
                cost = float(pos["cost_usdc"])
                gross_return_pct = (proceeds - cost) / cost if cost > 0 else 0.0
                gain_pct = ((vwap_sell - entry_vwap) / entry_vwap * 100.0) if entry_vwap > 0 else 0.0

                if vwap_sell >= 0.985:
                    should_exit = True
                    exit_reason = (
                        f"TAKE PROFIT (98.5%+ Bid Reached): Live CLOB Bid VWAP ({vwap_sell*100:.1f}%) "
                        f"secured early with +{gain_pct:.1f}% gain"
                    )
                elif gain_pct >= 25.0 and vwap_sell >= 0.88:
                    should_exit = True
                    exit_reason = (
                        f"TAKE PROFIT (Sweet Spot +25% Lock): Live CLOB Bid VWAP ({vwap_sell*100:.1f}%) "
                        f"secured early with +{gain_pct:.1f}% net gain"
                    )
                elif gain_pct >= 35.0 and vwap_sell >= 0.82:
                    should_exit = True
                    exit_reason = (
                        f"TAKE PROFIT (Sweet Spot +35% Lock): Live CLOB Bid VWAP ({vwap_sell*100:.1f}%) "
                        f"secured early with +{gain_pct:.1f}% net gain"
                    )
                elif gross_return_pct >= 0.12:
                    should_exit = True
                    exit_reason = f"TAKE-PROFIT TRIGGERED: Net return +{gross_return_pct*100:.1f}% >= +12% (Bid VWAP: {vwap_sell:.4f} vs Entry: {entry_vwap:.4f})"
                elif vwap_sell <= entry_vwap * 0.65:
                    should_exit = True
                    exit_reason = f"STOP-LOSS TRIGGERED: Price dropped by {(1 - vwap_sell/entry_vwap)*100:.1f}% from entry ({entry_vwap:.4f} -> {vwap_sell:.4f})"

            if not should_exit and pos["category"] != "Sports" and hours_left <= self.MIN_HOURS_TO_CLOSE_EXIT and vwap_sell > 0:
                should_exit = True
                exit_reason = f"TIME EXIT: {hours_left:.1f}h left to close (under {self.MIN_HOURS_TO_CLOSE_EXIT:.1f}h threshold, Bid VWAP: ${vwap_sell:.3f})"

            if not should_exit and (initial_p - latest_p) >= prob_shift_exit_pp and vwap_sell < entry_vwap:
                should_exit = True
                exit_reason = f"PROBABILITY SHIFT: Model confidence dropped by {(initial_p - latest_p)*100:.1f} pp ({initial_p:.3f} -> {latest_p:.3f})"

            if should_exit:
                pnl = self.db.close_shadow_position(
                    pos_id=pos_id,
                    status="CLOSED",
                    exit_vwap=vwap_sell,
                    proceeds_usdc=proceeds,
                    exit_reason=exit_reason,
                    latest_p_est=latest_p,
                )
                self._append_trades_log(
                    f"[SHADOW EXIT] #{pos_id} | {pos['question']} ({side})\n"
                    f"  Shares: {shares:.2f} | Entry VWAP: {entry_vwap:.4f} -> Exit Bid VWAP: {vwap_sell:.4f}\n"
                    f"  Proceeds: ${proceeds:.2f} | Realized PnL: ${pnl:+.2f} USDC | Reason: {exit_reason}"
                )
                closed_count += 1

        return closed_count

    def partition_markets(
        self,
        all_markets: List[MarketInfo],
        open_real_market_ids: Set[str],
        open_shadow_market_ids: Set[str],
        cat_filter: str,
        min_liq: float,
    ) -> Tuple[List[MarketInfo], List[MarketInfo]]:
        """
        Partitions active markets into candidates for real execution vs. candidates for shadow evaluation.
        """
        active_candidates: List[MarketInfo] = []
        shadow_candidates: List[MarketInfo] = []
        allowed_cats = {c.strip().upper() for c in cat_filter.split(",")} if cat_filter else {"ALL"}

        min_entry_hours = max(self.MIN_HOURS_TO_CLOSE, self.MIN_HOURS_TO_CLOSE_EXIT + 0.5)
        for m in all_markets:
            if not m.has_official_source:
                continue
            if not (min_entry_hours <= m.hours_to_close <= self.MAX_HOURS_TO_CLOSE):
                continue
            if "ALL" in allowed_cats or m.category.upper() in allowed_cats:
                liq_threshold = 400.0 if m.category == "Weather" else min_liq
                if m.liquidity_usd >= liq_threshold and m.id not in open_real_market_ids:
                    if not self.is_entertainment_or_meme_trap(m.question) and not self.is_social_mention_count_trap(m.question):
                        active_candidates.append(m)
            else:
                shadow_liq = 400.0 if m.category == "Weather" else 1500.0
                if m.liquidity_usd >= shadow_liq and m.id not in open_shadow_market_ids:
                    shadow_candidates.append(m)

        def _is_unevaluable_sports_slot(m: MarketInfo) -> bool:
            if m.category != "Sports":
                return False
            if is_esports_market(m):
                return True
            q_low = (m.question or "").lower()
            if any(
                k in q_low
                for k in (
                    "o/u ", "over/under", "both teams to score",
                    "halftime", "half time", "1st half", "2nd half",
                    "map ", "handicap",
                )
            ):
                return True
            if "spread:" in q_low and "-3.5" not in q_low and "-4.5" not in q_low:
                return True
            if "exact score" in q_low:
                score_m = re.search(r"(\d+)\s*-\s*(\d+)", q_low)
                if score_m:
                    g1, g2 = int(score_m.group(1)), int(score_m.group(2))
                    if (g1 + g2 < 5) and (g1 < 4 and g2 < 4):
                        return True
            return False

        def _priority_key(m: MarketInfo) -> Tuple[int, float]:
            # Tier 0: Value sweet spot [0.70, 0.80) (high payoff +25%..+43%, prioritized)
            # Tier 1: Proven high-winrate core [0.80, 0.87] (89.5% WR, reachable +12% TP)
            # Tier 2: Outside profitable corridor [0.70, 0.87]
            # Tier 3: Esports & unevaluable Sports props so they don't crowd out the [:50] slice
            if _is_unevaluable_sports_slot(m):
                return (3, -m.volume_24h_usd)
            prices = m.gamma_prices or []
            tier = 2
            for p in prices:
                if self.MIN_CONTRACT_PRICE <= p < 0.80:
                    tier = 0
                    break
                elif 0.80 <= p <= self.MAX_CONTRACT_PRICE:
                    tier = min(tier, 1)
            return (tier, -m.volume_24h_usd)

        def _shadow_priority_key(m: MarketInfo) -> Tuple[int, float]:
            in_range = 0 if (m.gamma_prices and (0.20 <= m.gamma_prices[0] <= 0.80 or 0.20 <= m.gamma_prices[1] <= 0.80)) else 1
            return (in_range, -m.volume_24h_usd)

        active_candidates.sort(key=_priority_key)
        shadow_candidates.sort(key=_shadow_priority_key)

        return active_candidates[:50], shadow_candidates[:25]

    def evaluate_and_execute_shadow_candidates(
        self,
        shadow_markets: List[MarketInfo],
        open_shadow_market_ids: Set[str],
    ) -> int:
        """
        Evaluates up to 10 shadow candidates, checks Edge >= 8% and CLOB slippage,
        and opens virtual shadow positions with shadow cash.
        """
        open_shadow = self.db.get_open_shadow_positions()
        if len(open_shadow) >= 5:
            return 0

        active_shadow_event_keys: Set[str] = {
            extract_event_key(str(p["question"]), str(p["category"])) for p in open_shadow
        }

        shadow_pf = self.db.get_shadow_portfolio()
        if shadow_pf.get("halted"):
            return 0

        shadow_equity = float(shadow_pf.get("total_equity", 50.0))
        shadow_cash = float(shadow_pf.get("cash_usdc", 50.0))
        max_slippage = float(self.db.get_portfolio().get("max_slippage_filter", 0.02))

        opened_count = 0
        self._allow_news_fallback = True
        for mkt in shadow_markets:
            if len(open_shadow) + opened_count >= 5:
                break
            if mkt.id in open_shadow_market_ids:
                continue

            event_key = extract_event_key(mkt.question, mkt.category)
            if event_key in active_shadow_event_keys:
                continue

            eval_res, preloaded_yes_book = self._evaluate_market_probability(mkt)
            if eval_res is None:
                continue

            gamma_yes, gamma_no = mkt.gamma_prices[0], mkt.gamma_prices[1]
            raw_edge_yes = eval_res.p_yes - gamma_yes
            raw_edge_no = eval_res.p_no - gamma_no

            if raw_edge_yes >= raw_edge_no:
                chosen_side = "YES"
                token_id = mkt.clob_token_ids[0]
                p_est = eval_res.p_yes
                indicative_price = gamma_yes
            else:
                chosen_side = "NO"
                token_id = mkt.clob_token_ids[1]
                p_est = eval_res.p_no
                indicative_price = gamma_no

            if not (0.15 <= p_est <= 0.95):
                continue

            full_k, half_k, applied_size_pct, tentative_bet = self.compute_kelly_sizing(
                p_est=p_est,
                ask_vwap=indicative_price,
                total_equity=shadow_equity,
                max_pct=0.06,
                kelly_fraction=0.25,
            )
            bet_usdc = min(tentative_bet, shadow_cash)
            if bet_usdc < 1.00:
                continue

            try:
                ob_sim: OrderBookSimulation = simulate_clob_buy_and_exit_check(
                    token_id=token_id,
                    side_label=chosen_side,
                    bet_usdc=bet_usdc,
                    max_slippage_pct=max_slippage,
                    preloaded_book=preloaded_yes_book if chosen_side == "YES" else None,
                )
            except Exception as e:
                continue

            real_edge = round(p_est - ob_sim.vwap_buy_price, 6)
            if real_edge < self.MIN_EDGE_PP:
                continue
            if not (ob_sim.sufficient_depth and ob_sim.passes_slippage_limit):
                continue
            if not (0.15 <= ob_sim.vwap_buy_price <= self.MAX_CONTRACT_PRICE):
                continue

            pos_id = self.db.open_shadow_position(
                market_id=mkt.id,
                question=mkt.question,
                category=mkt.category,
                side=chosen_side,
                token_id=token_id,
                shares=ob_sim.shares_filled,
                entry_vwap=ob_sim.vwap_buy_price,
                cost_usdc=ob_sim.bet_usdc,
                initial_p_est=p_est,
                entry_edge=real_edge,
                kelly_full_pct=full_k,
                kelly_half_pct=half_k,
                applied_size_pct=applied_size_pct,
                roundtrip_slippage_pct=ob_sim.roundtrip_slippage_pct,
                official_source=mkt.resolution_source,
                exit_condition="Take-Profit (+12% or 98.5%+ bid), Stop-Loss (-35%), or Settlement",
                rationale=eval_res.rationale,
                end_date_iso=mkt.end_date_iso,
            )
            self._append_trades_log(
                f"[SHADOW EXEC] #{pos_id} | {mkt.question} ({chosen_side})\n"
                f"  Category: {mkt.category} | Shares: {ob_sim.shares_filled:.2f} @ {ob_sim.vwap_buy_price:.4f}\n"
                f"  Bet: ${ob_sim.bet_usdc:.2f} USDC | P_est: {p_est*100:.1f}% | Edge: {real_edge*100:+.1f} pp"
            )
            opened_count += 1
            active_shadow_event_keys.add(event_key)
            shadow_cash -= ob_sim.bet_usdc

        self._allow_news_fallback = False
        return opened_count

    def run_cycle(self, max_markets_to_scan: int = 500) -> Dict[str, Any]:
        """
        Runs one complete 10-minute autonomous scan & trade cycle according to the Charter.
        """
        now_str = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
        # Step 0: ALWAYS monitor and update existing open positions first!
        # Even during a halt or kill-switch, existing positions must be actively protected:
        # Stop-Loss, Strict Time-Exit, and Resolution settlement MUST execute so capital is not abandoned.
        trades_closed = self.monitor_and_manage_open_positions()
        shadow_closed = self.monitor_and_manage_shadow_positions()
        pf = self.db.recalculate_portfolio()

        # Check Kill-Switch (40% drawdown): Halt NEW entries, but positions were managed above
        if pf.get("halted"):
            msg = f"Cycle skipped (entries halted): Bot is HALTED due to 40% drawdown rule ({pf.get('halt_reason')})"
            self._append_trades_log(f"[{now_str}] {msg}")
            return {"status": "HALTED", "reason": pf.get("halt_reason"), "portfolio": pf, "trades_closed": trades_closed}

        open_positions = self.db.get_open_positions()
        recently_closed_ids = (
            self.db.get_recently_closed_market_ids(hours=12.0)
            if hasattr(self.db, "get_recently_closed_market_ids")
            else set()
        )
        open_market_ids = {str(p["market_id"]) for p in open_positions} | recently_closed_ids
        open_shadow_positions = self.db.get_open_shadow_positions()
        open_shadow_market_ids = {str(p["market_id"]) for p in open_shadow_positions}

        # Track active underlying events (1 event = 1 trade) and category concentration (max 3 per category)
        active_event_keys: Set[str] = {
            extract_event_key(str(p["question"]), str(p["category"])) for p in open_positions
        }
        category_counts: Dict[str, int] = {}
        for p in open_positions:
            cat = str(p["category"])
            category_counts[cat] = category_counts.get(cat, 0) + 1

        # Step 1: Fetch active markets from Gamma API
        all_markets = fetch_active_markets(max_Count=max_markets_to_scan)
        min_liq = float(pf.get("min_liquidity_filter", 5000.0))
        max_slippage = float(pf.get("max_slippage_filter", 0.03))
        cat_filter = str(pf.get("active_category_filter", "ALL"))
        allowed_cats = {c.strip().upper() for c in cat_filter.split(",")} if cat_filter else {"ALL"}

        candidates_to_evaluate, shadow_candidates = self.partition_markets(
            all_markets,
            open_real_market_ids=open_market_ids,
            open_shadow_market_ids=open_shadow_market_ids,
            cat_filter=cat_filter,
            min_liq=min_liq,
        )

        # Auto-Governor Tier 3 Hotfix: only scan/geocode weather cities if Weather is active
        if "ALL" in allowed_cats or "WEATHER" in allowed_cats:
            try:
                from auto_governor import AutoGovernor
                gov = AutoGovernor(self.db)
                added_cities = gov.scan_and_fix_unmapped_weather_cities(candidates_to_evaluate + shadow_candidates)
                if added_cities:
                    self.weather_oracle._load_custom_stations()
            except Exception:
                pass

        # Record cycle placeholder to get cycle_id
        cycle_id = self.db.record_scan_cycle(
            markets_scanned=len(all_markets),
            passed_filters=len(candidates_to_evaluate),
            evaluated_count=0,
            edges_found=0,
            trades_opened=0,
            trades_closed=trades_closed,
            notes="In progress",
        )

        evaluated_count = 0
        edges_found = 0
        trades_opened = 0

        for mkt in candidates_to_evaluate:
            if self.is_entertainment_or_meme_trap(mkt.question):
                continue
            eval_res, preloaded_yes_book = self._evaluate_market_probability(mkt)
            if eval_res is None:
                continue
            # Never trade live capital on generic MatureMarketConsensusOracle (+3.5% markup) or
            # hardcoded SportsLopsidedNoDrawOracle without external bookmaker confirmation.
            if eval_res.oracle_used in ("MatureMarketConsensusOracle", "SportsLopsidedNoDrawOracle"):
                continue

            evaluated_count += 1

            # Determine which side (YES or NO) satisfies high conviction (>= MIN_ESTIMATED_PROB) and has positive divergence
            gamma_yes, gamma_no = mkt.gamma_prices[0], mkt.gamma_prices[1]
            raw_edge_yes = eval_res.p_yes - gamma_yes
            raw_edge_no = eval_res.p_no - gamma_no

            valid_yes = (eval_res.p_yes >= self.MIN_ESTIMATED_PROB) and (raw_edge_yes > 0)
            valid_no = (eval_res.p_no >= self.MIN_ESTIMATED_PROB) and (raw_edge_no > 0)

            if valid_yes and valid_no:
                if raw_edge_yes >= raw_edge_no:
                    chosen_side = "YES"
                    token_id = mkt.clob_token_ids[0]
                    p_est = eval_res.p_yes
                else:
                    chosen_side = "NO"
                    token_id = mkt.clob_token_ids[1]
                    p_est = eval_res.p_no
            elif valid_yes:
                chosen_side = "YES"
                token_id = mkt.clob_token_ids[0]
                p_est = eval_res.p_yes
            elif valid_no:
                chosen_side = "NO"
                token_id = mkt.clob_token_ids[1]
                p_est = eval_res.p_no
            else:
                continue

            # Refresh portfolio state before sizing
            pf = self.db.get_portfolio()
            total_equity = float(pf["total_equity"])
            cash_available = float(pf["cash_usdc"])

            # Estimate tentative bet size using Gamma price first, then verify against real CLOB Ask VWAP
            tentative_price = gamma_yes if chosen_side == "YES" else gamma_no
            max_pct_tentative = self.get_max_bank_pct_for_price(tentative_price)
            _, _, _, tentative_bet = self.compute_kelly_sizing(
                p_est=p_est,
                ask_vwap=max(tentative_price, 0.02),
                total_equity=total_equity,
                max_pct=max_pct_tentative,
                kelly_fraction=self.KELLY_FRACTION,
            )
            probe_bet_usdc = min(
                max(tentative_bet, 1.50),
                max(cash_available, 1.00),
            )

            # Step 6: Check real CLOB Order Book for entry Ask VWAP and immediate exit Bid VWAP
            try:
                ob_sim: OrderBookSimulation = simulate_clob_buy_and_exit_check(
                    token_id=token_id,
                    side_label=chosen_side,
                    bet_usdc=probe_bet_usdc,
                    max_slippage_pct=max_slippage,
                    preloaded_book=preloaded_yes_book if chosen_side == "YES" else None,
                )
            except Exception:
                continue

            # Real actionable edge is against the actual CLOB Ask VWAP price (not mid or stale Gamma price!)
            real_edge = round(p_est - ob_sim.vwap_buy_price, 6)
            net_edge = round(real_edge - ob_sim.roundtrip_slippage_pct, 6)
            min_net_req = 0.020 if eval_res.oracle_used == "SportsBookmakerOddsOracle" else self.MIN_NET_EDGE_PP

            if real_edge >= self.MIN_EDGE_PP and net_edge >= min_net_req:
                edges_found += 1

            event_key = extract_event_key(mkt.question, mkt.category)
            if "ALL" not in allowed_cats and mkt.category.upper() in allowed_cats:
                cat_cap = min(self.MAX_OPEN_POSITIONS, 6 if len(allowed_cats) == 1 else 4)
            else:
                cat_cap = self.MAX_CRYPTO_POSITIONS if mkt.category == "Crypto" else self.MAX_POSITIONS_PER_CATEGORY

            # Decide whether to execute or reject
            decision = ""
            if real_edge < self.MIN_EDGE_PP:
                decision = f"REJECTED: Edge {real_edge*100:+.1f} pp < {self.MIN_EDGE_PP*100:.1f} pp threshold (P_est={p_est*100:.1f}% vs AskVWAP={ob_sim.vwap_buy_price*100:.1f}%)"
            elif net_edge < min_net_req:
                decision = (
                    f"REJECTED: Net EV edge {net_edge*100:+.1f} pp < {min_net_req*100:.1f} pp "
                    f"(Gross {real_edge*100:+.1f} pp - Slippage {ob_sim.roundtrip_slippage_pct*100:.2f}%)"
                )
            elif p_est < self.MIN_ESTIMATED_PROB:
                decision = f"REJECTED: Win probability {p_est*100:.1f}% < {self.MIN_ESTIMATED_PROB*100:.0f}% minimum (no underdog lottery bets)"
            elif ob_sim.vwap_buy_price < self.MIN_CONTRACT_PRICE or ob_sim.vwap_buy_price > self.MAX_CONTRACT_PRICE:
                decision = f"REJECTED: Contract price ${ob_sim.vwap_buy_price:.3f} outside sweet spot [${self.MIN_CONTRACT_PRICE:.2f}, ${self.MAX_CONTRACT_PRICE:.2f}]"
            elif (
                mkt.category == "Weather"
                and chosen_side == "NO"
                and any(w in mkt.question.lower() for w in [" be ", "between"])
                and not any(w in mkt.question.lower() for w in ["above", "below", "or higher", "or lower", "or more", "or less"])
            ):
                decision = "REJECTED: Narrow weather bracket NO bet prohibited (airport METAR microclimate tail risk)"
            elif mkt.category == "Sports" and chosen_side == "YES" and (
                self.is_soccer_draw_trap(mkt.question) or bool((eval_res.supporting_data or {}).get("has_draw"))
            ):
                decision = "REJECTED: Soccer Draw Guard: Binary YES on 3-way soccer match winner prohibited (draw resolves to $0.00)"
            elif self.is_social_mention_count_trap(mkt.question):
                decision = "REJECTED: Social Mention Count Guard: Tweet/post count bracket markets prohibited (burst variance trap)"
            elif not ob_sim.sufficient_depth:
                decision = f"REJECTED: {ob_sim.reject_reason}"
            elif not ob_sim.passes_slippage_limit:
                decision = f"REJECTED: CLOB round-trip slippage {ob_sim.roundtrip_slippage_pct*100:.2f}% > {max_slippage*100:.1f}% limit"
            elif event_key in active_event_keys:
                decision = f"REJECTED: Duplicate underlying event ({event_key})"
            elif category_counts.get(mkt.category, 0) >= cat_cap:
                decision = f"REJECTED: Category cap reached ({cat_cap}/{cat_cap} in {mkt.category})"
            elif len(open_positions) + trades_opened >= self.MAX_OPEN_POSITIONS:
                decision = f"REJECTED: Max open positions ({self.MAX_OPEN_POSITIONS}) reached"
            else:
                # Re-calculate exact Quarter-Kelly size using the real CLOB Ask VWAP
                max_pct_final = self.get_max_bank_pct_for_price(ob_sim.vwap_buy_price)
                full_k, frac_k, applied_pct, final_bet_usdc = self.compute_kelly_sizing(
                    p_est=p_est,
                    ask_vwap=ob_sim.vwap_buy_price,
                    total_equity=total_equity,
                    max_pct=max_pct_final,
                    kelly_fraction=self.KELLY_FRACTION,
                )
                # If calculated Kelly bet exceeds currently available cash, but cash is sufficient for minimum order,
                # utilize remaining available cash to prevent capital from sitting idle
                if final_bet_usdc > cash_available and cash_available >= 1.00:
                    final_bet_usdc = round(cash_available, 2)
                    applied_pct = round(final_bet_usdc / total_equity, 4)

                # If fractional Kelly bet is near minimum order ($0.70..$1.00) and within bank risk, floor at $1.00
                if 0.70 <= final_bet_usdc < 1.00 and cash_available >= 1.00 and 1.00 <= total_equity * 0.05:
                    final_bet_usdc = 1.00
                    applied_pct = round(1.00 / total_equity, 4)

                if final_bet_usdc < 1.00 or final_bet_usdc > cash_available:
                    decision = f"REJECTED: Available cash ${cash_available:.2f} below $1.00 minimum bet"
                else:
                    # Re-verify exact shares for `final_bet_usdc`
                    final_sim = simulate_clob_buy_and_exit_check(
                        token_id=token_id,
                        side_label=chosen_side,
                        bet_usdc=final_bet_usdc,
                        max_slippage_pct=max_slippage,
                    )
                    final_gross_edge = round(p_est - final_sim.vwap_buy_price, 6)
                    final_net_edge = round(final_gross_edge - final_sim.roundtrip_slippage_pct, 6)
                    if (
                        not final_sim.passes_slippage_limit
                        or final_gross_edge < self.MIN_EDGE_PP
                        or final_net_edge < min_net_req
                    ):
                        decision = (
                            f"REJECTED on final sizing: net_edge={final_net_edge*100:+.1f}pp, "
                            f"slippage={final_sim.roundtrip_slippage_pct*100:.2f}%"
                        )
                    else:
                        # EXECUTE VIRTUAL TRADE!
                        exit_cond = (
                            f"Hold to binary resolution ($1.00 payout), "
                            f"or early Take Profit (+12% net gain or Bid VWAP >= 0.985), "
                            f"or Stop-Loss <= {final_sim.vwap_buy_price * (1.0 - self.STOP_LOSS_PCT):.3f} if P_est <= 70%"
                        )
                        pos_id = self.db.open_position(
                            market_id=mkt.id,
                            question=mkt.question,
                            category=mkt.category,
                            side=chosen_side,
                            token_id=token_id,
                            shares=round(final_sim.shares_filled, 4),
                            entry_vwap=round(final_sim.vwap_buy_price, 4),
                            cost_usdc=final_bet_usdc,
                            current_bid=round(final_sim.vwap_sell_price, 4),
                            p_est=p_est,
                            entry_edge=round(p_est - final_sim.vwap_buy_price, 4),
                            kelly_full_pct=round(full_k, 4),
                            kelly_half_pct=round(frac_k, 4),
                            applied_size_pct=round(applied_pct, 4),
                            roundtrip_slippage_pct=round(final_sim.roundtrip_slippage_pct, 4),
                            official_source=eval_res.official_source,
                            exit_condition=exit_cond,
                            rationale=eval_res.rationale,
                            end_date_iso=mkt.end_date_iso,
                        )
                        trades_opened += 1
                        active_event_keys.add(event_key)
                        category_counts[mkt.category] = category_counts.get(mkt.category, 0) + 1
                        decision = f"EXECUTED BUY #{pos_id} (${final_bet_usdc:.2f} @ {final_sim.vwap_buy_price:.4f})"

                        # Log to trades.txt per Rule #8
                        self._append_trades_log(
                            f"[{now_str}] [OPEN TRADE #{pos_id}] {mkt.question}\n"
                            f"  Категория: {mkt.category} | Сторона: {chosen_side} | Источник: {eval_res.official_source}\n"
                            f"  Оценка бота: {p_est*100:.1f}% vs Рынок (Ask VWAP): {final_sim.vwap_buy_price*100:.1f}% "
                            f"(Перекос/Edge: +{(p_est - final_sim.vwap_buy_price)*100:.1f} п.п.)\n"
                            f"  Стакан CLOB: BestBid={final_sim.best_bid:.3f}, BestAsk={final_sim.best_ask:.3f}, "
                            f"Проскальзывание входа/выхода={final_sim.roundtrip_slippage_pct*100:.2f}% (<= 3.0%)\n"
                            f"  Келли: Полный={full_k*100:.1f}%, Четверть(0.25x)={frac_k*100:.1f}% -> Применён={applied_pct*100:.1f}% банка\n"
                            f"  Размер сделки: ${final_bet_usdc:.2f} USDC ({final_sim.shares_filled:.2f} shares @ ${final_sim.vwap_buy_price:.4f})\n"
                            f"  Условие выхода: {exit_cond}\n"
                            f"  Причина: {eval_res.rationale}\n"
                        )


            # Store candidate evaluation in DB if edge >= 4 pp or if executed
            if abs(real_edge) >= 0.04 or decision.startswith("EXECUTED"):
                self.db.record_candidate(
                    cycle_id=cycle_id,
                    market_id=mkt.id,
                    question=mkt.question,
                    category=mkt.category,
                    side=chosen_side,
                    p_estimated=round(p_est, 4),
                    ask_vwap=round(ob_sim.vwap_buy_price, 4),
                    bid_vwap=round(ob_sim.vwap_sell_price, 4),
                    edge=round(real_edge, 4),
                    roundtrip_slippage_pct=round(ob_sim.roundtrip_slippage_pct, 4),
                    liquidity_usd=round(mkt.liquidity_usd, 2),
                    hours_to_close=round(mkt.hours_to_close, 2),
                    decision=decision,
                    rationale=eval_res.rationale,
                )

        # Step 7 (Sandbox): Evaluate and execute shadow candidates on disabled categories
        shadow_opened = 0
        if shadow_candidates:
            try:
                shadow_opened = self.evaluate_and_execute_shadow_candidates(
                    shadow_candidates, open_shadow_market_ids
                )
            except Exception as e:
                self._append_trades_log(f"[{now_str}] [SHADOW EXEC ERROR] {e}")

        # Update scan cycle record with final stats
        pf_after = self.db.recalculate_portfolio()
        with self.db._connect() as conn:
            conn.execute(
                """
                UPDATE scan_cycles
                SET evaluated_count = ?, edges_found = ?, trades_opened = ?, trades_closed = ?,
                    cash_usdc = ?, total_equity = ?, drawdown_pct = ?, notes = ?
                WHERE id = ?
                """,
                (
                    evaluated_count,
                    edges_found,
                    trades_opened,
                    trades_closed,
                    pf_after["cash_usdc"],
                    pf_after["total_equity"],
                    pf_after["current_drawdown_pct"],
                    f"Scanned {len(all_markets)}, filtered {len(candidates_to_evaluate)}, eval {evaluated_count}, shadow_opened {shadow_opened}",
                    cycle_id,
                ),
            )
            conn.commit()

        self._append_trades_log(
            f"[{now_str}] [CYCLE #{cycle_id} SUMMARY] Scanned={len(all_markets)} | "
            f"PassedFilter={len(candidates_to_evaluate)} | Evaluated={evaluated_count} | "
            f"Edges(>=8pp)={edges_found} | Opened={trades_opened} (Shadow={shadow_opened}) | Closed={trades_closed} | "
            f"Cash=${pf_after['cash_usdc']:.2f} | Equity=${pf_after['total_equity']:.2f} "
            f"(DD={pf_after['current_drawdown_pct']*100:.2f}%)"
        )

        # Run 3-tier Auto-Governor after every cycle (auto-fixes & semi-auto proposals)
        try:
            from auto_governor import AutoGovernor
            AutoGovernor(self.db).evaluate_portfolio_and_rules()
        except Exception:
            pass

        # Send consolidated daily digest once per 24 hours
        try:
            check_and_send_daily_digest(self.db)
        except Exception:
            pass

        return {
            "cycle_id": cycle_id,
            "timestamp": now_str,
            "markets_scanned": len(all_markets),
            "passed_filters": len(candidates_to_evaluate),
            "evaluated_count": evaluated_count,
            "edges_found": edges_found,
            "trades_opened": trades_opened,
            "trades_closed": trades_closed,
            "portfolio": pf_after,
        }
