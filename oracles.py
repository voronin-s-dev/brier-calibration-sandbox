"""
Quantitative & Real-Time Data Oracles for Polymarket Probability Estimation:
1. CryptoOracle: Live Binance spot + klines (exact Polymarket resolution source) with
   Geometric Brownian Motion First-Passage Barrier & Log-Normal Terminal probabilities.
2. WeatherOracle: Live Open-Meteo / Airport Station (NOAA KORD, KAUS, KLGA, EGLC, EDDM, VHHH, ZSPD...)
   temperature max forecast & hourly observation probability distributions.
3. NewsSentimentOracle: Live Google News RSS + CLOB Orderbook Microstructure Imbalance analyzer.
"""

import json
import math
import os
import re
import time
import unicodedata
import urllib.parse
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from http_tls import fetch_standard_url
from polymarket_api import MarketInfo


def norm_cdf(x: float) -> float:
    """Standard normal cumulative distribution function."""
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def calibrate_probability(p_raw: float, p_market: float, oracle_weight: float = 0.65) -> float:
    """
    Applies Bayesian shrinkage toward the market prior to prevent model overconfidence,
    while preserving genuine quantitative edge without over-dampening signals.
    P_cal = w * P_raw + (1 - w) * P_market, clamped to [0.02, 0.98].
    """
    p_market_clamped = min(max(p_market, 0.02), 0.98)
    blended = oracle_weight * p_raw + (1.0 - oracle_weight) * p_market_clamped
    return min(max(blended, 0.02), 0.98)


@dataclass
class EvaluationResult:
    market_id: str
    question: str
    category: str
    oracle_used: str
    official_source: str
    p_yes: float
    p_no: float
    confidence: float  # 0.0 to 1.0
    rationale: str
    supporting_data: Dict[str, Any] = field(default_factory=dict)


class CryptoOracle:
    """
    Quantitative Crypto Oracle using official Binance USDT spot klines.
    Calculates exact barrier-touching ("dip to" / "reach") and terminal ("above") probabilities
    using a multi-timeframe Parkinson + Close-to-Close volatility estimator with realistic asset floors.
    """

    SYMBOLS = {
        "bitcoin": "BTCUSDT",
        "btc": "BTCUSDT",
        "ethereum": "ETHUSDT",
        "eth": "ETHUSDT",
        "solana": "SOLUSDT",
        "sol": "SOLUSDT",
        "xrp": "XRPUSDT",
        "dogecoin": "DOGEUSDT",
        "doge": "DOGEUSDT",
        "bnb": "BNBUSDT",
    }

    # Realistic implied volatility floors (annualized -> hourly equivalent)
    # Prevents false "barrier impossible" outputs during 24-48h consolidation periods
    VOLATILITY_FLOORS = {
        "BTCUSDT": 0.0050,  # ~47% annualized floor
        "ETHUSDT": 0.0060,  # ~56% annualized floor
        "SOLUSDT": 0.0075,  # ~70% annualized floor
        "XRPUSDT": 0.0070,  # ~65% annualized floor
        "DOGEUSDT": 0.0085, # ~80% annualized floor
        "BNBUSDT": 0.0055,  # ~51% annualized floor
    }

    def __init__(self) -> None:
        self._cache: Dict[str, Dict[str, Any]] = {}

    def _fetch_klines_multisource(self, symbol: str) -> Tuple[Optional[str], Optional[List[List[Any]]]]:
        """
        Fetches hourly candles across 3 redundant sources:
        1. Binance API (preferred if available)
        2. Kraken Public API (global, fully accessible in US & GitHub Actions)
        3. Coinbase Public API (native US institutional exchange)
        """
        # 1. Binance
        try:
            url = f"https://api.binance.com/api/v3/klines?symbol={symbol}&interval=1h&limit=720"
            kl = fetch_standard_url(url, timeout=5.0)
            if kl and len(kl) >= 10:
                return "Binance", [[int(k[0]), float(k[1]), float(k[2]), float(k[3]), float(k[4])] for k in kl]
        except Exception:
            pass

        # 2. Kraken (failsafe for US cloud environments)
        try:
            km = {"BTCUSDT": "XBTUSD", "ETHUSDT": "ETHUSD", "SOLUSDT": "SOLUSD", "XRPUSDT": "XRPUSD", "DOGEUSDT": "XDGUSD"}
            pair = km.get(symbol)
            if pair:
                url = f"https://api.kraken.com/0/public/OHLC?pair={pair}&interval=60"
                d = fetch_standard_url(url, timeout=5.0)
                if d and isinstance(d, dict) and "result" in d:
                    pk = [k for k in d["result"].keys() if k != "last"][0]
                    candles = d["result"][pk]
                    if candles and len(candles) >= 10:
                        return "Kraken", [[int(c[0]) * 1000, float(c[1]), float(c[2]), float(c[3]), float(c[4])] for c in candles[-720:]]
        except Exception:
            pass

        # 3. Coinbase
        try:
            cm = {"BTCUSDT": "BTC", "ETHUSDT": "ETH", "SOLUSDT": "SOL", "XRPUSDT": "XRP", "DOGEUSDT": "DOGE"}
            coin = cm.get(symbol)
            if coin:
                url = f"https://api.exchange.coinbase.com/products/{coin}-USD/candles?granularity=3600"
                raw = fetch_standard_url(url, timeout=5.0)
                if raw and isinstance(raw, list) and len(raw) >= 10:
                    return "Coinbase", [[int(c[0]) * 1000, float(c[3]), float(c[2]), float(c[1]), float(c[4])] for c in reversed(raw[:300])]
        except Exception:
            pass

        return None, None

    def _get_symbol_stats(self, symbol: str) -> Optional[Dict[str, Any]]:
        if symbol in self._cache:
            return self._cache[symbol]
        try:
            source, klines = self._fetch_klines_multisource(symbol)
            if not klines or len(klines) < 10:
                return None

            closes = [float(k[4]) for k in klines]
            highs = [float(k[2]) for k in klines]
            lows = [float(k[3]) for k in klines]
            current_price = closes[-1]

            # 1. Close-to-close log returns variance
            log_returns = [
                math.log(closes[i] / closes[i - 1])
                for i in range(1, len(closes))
                if closes[i - 1] > 0
            ]
            mean_ret = sum(log_returns) / len(log_returns)
            var_close = sum((r - mean_ret) ** 2 for r in log_returns) / max(1, len(log_returns) - 1)

            # 2. Parkinson range-based variance: (ln(H/L))^2 / (4 * ln(2))
            park_terms = [
                (math.log(max(h, l * 1.0001) / max(l, 1e-6)) ** 2) / (4.0 * math.log(2.0))
                for h, l in zip(highs, lows)
                if h > 0 and l > 0
            ]
            var_park = sum(park_terms) / max(1, len(park_terms))

            # 3. Blended realized variance + asset-class floor
            blended_var = 0.40 * var_close + 0.60 * var_park
            floor_vol = self.VOLATILITY_FLOORS.get(symbol, 0.0055)
            hourly_vol = max(math.sqrt(max(blended_var, 1e-6)), floor_vol)

            # Also get today's high/low since 04:00 UTC (00:00 ET) and Month-to-date high/low
            now_utc = datetime.now(timezone.utc)
            et_midnight_utc = now_utc.replace(hour=4, minute=0, second=0, microsecond=0)
            if now_utc.hour < 4:
                et_midnight_ms = int((et_midnight_utc.timestamp() - 86400) * 1000)
            else:
                et_midnight_ms = int(et_midnight_utc.timestamp() * 1000)

            month_start_utc = now_utc.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
            month_start_ms = int(month_start_utc.timestamp() * 1000)

            today_highs = [float(k[2]) for k in klines if int(k[0]) >= et_midnight_ms]
            today_lows = [float(k[3]) for k in klines if int(k[0]) >= et_midnight_ms]

            month_highs = [float(k[2]) for k in klines if int(k[0]) >= month_start_ms]
            month_lows = [float(k[3]) for k in klines if int(k[0]) >= month_start_ms]

            stats = {
                "symbol": symbol,
                "source": source,
                "current_price": current_price,
                "hourly_vol": hourly_vol,
                "annual_vol": hourly_vol * math.sqrt(24 * 365),
                "today_high": max(today_highs) if today_highs else highs[-1],
                "today_low": min(today_lows) if today_lows else lows[-1],
                "month_high": max(month_highs) if month_highs else max(highs),
                "month_low": min(month_lows) if month_lows else min(lows),
                "high_24h": max(highs[-24:]),
                "low_24h": min(lows[-24:]),
                "et_midnight_ms": et_midnight_ms,
                "month_start_ms": month_start_ms,
                "klines": [(int(k[0]), float(k[2]), float(k[3])) for k in klines],
            }
            self._cache[symbol] = stats
            return stats
        except Exception:
            return None

    def evaluate(self, market: MarketInfo) -> Optional[EvaluationResult]:
        q_lower = market.question.lower()

        # Detect crypto symbol
        symbol = None
        for kw, sym in self.SYMBOLS.items():
            if re.search(rf"\b{kw}\b", q_lower):
                symbol = sym
                break
        if not symbol:
            return None

        # Parse dollar target(s) like $82,000 or $2,600 or $180
        price_matches = re.findall(r"\$([0-9,]+(?:\.[0-9]+)?)", market.question)
        if not price_matches:
            return None

        targets = [float(p.replace(",", "")) for p in price_matches]
        stats = self._get_symbol_stats(symbol)
        if not stats:
            return None

        s0 = stats["current_price"]
        sigma_h = stats["hourly_vol"]
        tau = max(market.hours_to_close, 0.25)
        # Apply fat-tail jump multipliers: 1.12x for terminal strikes, 1.35x for barrier first-passage wicks
        sigma_total = sigma_h * math.sqrt(tau) * 1.12
        sigma_barrier = sigma_h * math.sqrt(tau) * 1.35

        target = targets[0]
        # Avoid non-price dollar mentions (e.g., "$1B market cap")
        if target < 0.01 * s0 or target > 10.0 * s0:
            return None

        p_yes: Optional[float] = None
        mode_desc = ""

        is_month_event = any(m in q_lower for m in ["in october", "in november", "in december", "in january", "in february", "in march", "in april", "in may", "in june", "in july", "in august", "in september", "month"])
        ref_low = stats.get("month_low", stats["today_low"]) if is_month_event else stats["today_low"]
        ref_high = stats.get("month_high", stats["today_high"]) if is_month_event else stats["today_high"]

        # Respect market creation timestamp so pre-creation price action never triggers false touches
        created_raw = (market.raw or {}).get("createdAt") or (market.raw or {}).get("startDate")
        if created_raw and stats.get("klines"):
            try:
                created_dt = datetime.fromisoformat(str(created_raw).replace("Z", "+00:00"))
                created_ms = int(created_dt.timestamp() * 1000)
                base_ms = stats.get("month_start_ms", 0) if is_month_event else stats.get("et_midnight_ms", 0)
                since_ms = max(base_ms, created_ms)
                post_candles = [c for c in stats["klines"] if c[0] >= since_ms]
                ref_high = max((c[1] for c in post_candles), default=s0)
                ref_low = min((c[2] for c in post_candles), default=s0)
            except Exception:
                pass

        # Case 1: "dip to $X"
        if "dip to" in q_lower or "fall to" in q_lower or "drop to" in q_lower:
            if s0 <= target or (tau <= 720 and ref_low <= target):
                p_yes = 0.995
                mode_desc = f"{symbol} already touched/below ${target:,.0f} (Current=${s0:,.2f}, RefLow=${ref_low:,.2f})"
            else:
                # Reflection principle for first-passage time with crypto fat-tail jump multiplier (1.35x)
                dist = abs(math.log(s0 / target))
                p_touch = math.erfc(dist / (sigma_barrier * math.sqrt(2.0)))
                p_yes = min(max(p_touch, 0.005), 0.99)
                mode_desc = (
                    f"First-passage dip model: {symbol}=${s0:,.2f} -> barrier=${target:,.0f} "
                    f"({(target - s0)/s0*100:+.2f}%), vol_h={sigma_h*100:.2f}%, tau={tau:.1f}h => P(touch)={p_yes*100:.1f}%"
                )

        # Case 2: "reach $X" or "hit $X"
        elif "reach" in q_lower or "hit" in q_lower or "touch" in q_lower:
            if (target >= s0 and ref_high >= target) or (target <= s0 and ref_low <= target):
                p_yes = 0.995
                mode_desc = f"{symbol} already reached ${target:,.0f} (Current=${s0:,.2f}, RefHigh=${ref_high:,.2f})"
            else:
                dist = abs(math.log(s0 / target))
                p_touch = math.erfc(dist / (sigma_barrier * math.sqrt(2.0)))
                p_yes = min(max(p_touch, 0.005), 0.99)
                mode_desc = (
                    f"First-passage reach model: {symbol}=${s0:,.2f} -> barrier=${target:,.0f} "
                    f"({(target - s0)/s0*100:+.2f}%), vol_h={sigma_h*100:.2f}%, tau={tau:.1f}h => P(touch)={p_yes*100:.1f}%"
                )

        # Case 3: "above $X", "over $X", "higher than $X", "greater than $X", "more than $X"
        elif any(k in q_lower for k in ("above", "over", "higher than", "greater than", "more than")):
            d2 = (math.log(s0 / target) - 0.5 * (sigma_total ** 2)) / sigma_total
            p_yes = min(max(norm_cdf(d2), 0.005), 0.995)
            mode_desc = (
                f"Terminal GBM model: {symbol}=${s0:,.2f} vs strike=${target:,.0f} "
                f"({(s0 - target)/target*100:+.2f}%), vol_h={sigma_h*100:.2f}%, tau={tau:.1f}h => P(S_T > K)={p_yes*100:.1f}%"
            )

        # Case 3b: "below $X", "less than $X", "lower than $X", "under $X"
        elif (
            any(k in q_lower for k in ("below", "less than", "lower than"))
            or re.search(r"\bunder\b", q_lower)
        ):
            d2 = (math.log(s0 / target) - 0.5 * (sigma_total ** 2)) / sigma_total
            p_yes = min(max(1.0 - norm_cdf(d2), 0.005), 0.995)
            mode_desc = (
                f"Terminal GBM model: {symbol}=${s0:,.2f} vs strike=${target:,.0f} "
                f"({(s0 - target)/target*100:+.2f}%), vol_h={sigma_h*100:.2f}%, tau={tau:.1f}h => P(S_T < K)={p_yes*100:.1f}%"
            )

        # Case 4: "between $X and $Y"
        elif "between" in q_lower and len(targets) >= 2:
            low_k, high_k = min(targets[0], targets[1]), max(targets[0], targets[1])
            d2_low = (math.log(s0 / low_k) - 0.5 * (sigma_total ** 2)) / sigma_total
            d2_high = (math.log(s0 / high_k) - 0.5 * (sigma_total ** 2)) / sigma_total
            p_yes = min(max(norm_cdf(d2_low) - norm_cdf(d2_high), 0.005), 0.99)
            mode_desc = (
                f"Terminal range model: {symbol}=${s0:,.2f} in [${low_k:,.0f}, ${high_k:,.0f}], "
                f"vol_h={sigma_h*100:.2f}%, tau={tau:.1f}h => P={p_yes*100:.1f}%"
            )

        if p_yes is None:
            return None

        # Apply Bayesian shrinkage toward market prior unless barrier already touched or extreme conviction
        mkt_prior = market.gamma_prices[0] if market.gamma_prices else 0.5
        if p_yes < 0.98 and p_yes > 0.02:
            p_raw = p_yes
            p_yes = calibrate_probability(p_raw, mkt_prior, oracle_weight=0.75)
            mode_desc += f" -> Calibrated(0.75x)={p_yes*100:.1f}%"

        src_label = stats.get("source", "Binance")
        return EvaluationResult(
            market_id=market.id,
            question=market.question,
            category="Crypto",
            oracle_used=f"CryptoQuantitativeGBM_{src_label}",
            official_source=f"{src_label} {symbol} 1m/1h Spot Klines",
            p_yes=round(p_yes, 4),
            p_no=round(1.0 - p_yes, 4),
            confidence=0.82,
            rationale=mode_desc,
            supporting_data=stats,
        )


class WeatherOracle:
    """
    Official Airport Weather Station Oracle using Open-Meteo high-resolution models
    mapped to exact NOAA / METAR airport coordinates used by Polymarket rules.
    """

    STATIONS: Dict[str, Tuple[float, float, str, str, str]] = {
        "chicago": (41.9742, -87.9073, "America/Chicago", "fahrenheit", "NOAA KORD (Chicago O'Hare)"),
        "new york": (40.7769, -73.8740, "America/New_York", "fahrenheit", "NOAA KLGA (NYC LaGuardia)"),
        "nyc": (40.7769, -73.8740, "America/New_York", "fahrenheit", "NOAA KLGA (NYC LaGuardia)"),
        "austin": (30.1975, -97.6664, "America/Chicago", "fahrenheit", "NOAA KAUS (Austin-Bergstrom)"),
        "miami": (25.7959, -80.2870, "America/New_York", "fahrenheit", "NOAA KMIA (Miami Intl)"),
        "los angeles": (33.9416, -118.4085, "America/Los_Angeles", "fahrenheit", "NOAA KLAX (Los Angeles)"),
        "dallas": (32.8998, -97.0403, "America/Chicago", "fahrenheit", "NOAA KDFW (Dallas/Fort Worth)"),
        "atlanta": (33.6407, -84.4277, "America/New_York", "fahrenheit", "NOAA KATL (Atlanta)"),
        "seattle": (47.4502, -122.3088, "America/Los_Angeles", "fahrenheit", "NOAA KSEA (Seattle-Tacoma)"),
        "london": (51.5048, 0.0495, "Europe/London", "celsius", "METAR EGLC (London City Airport)"),
        "munich": (48.3537, 11.7750, "Europe/Berlin", "celsius", "METAR EDDM (Munich Airport)"),
        "paris": (49.0097, 2.5479, "Europe/Paris", "celsius", "METAR LFPG (Paris CDG)"),
        "hong kong": (22.3080, 113.9185, "Asia/Hong_Kong", "celsius", "HKO / VHHH (Hong Kong Intl)"),
        "shanghai": (31.1443, 121.8083, "Asia/Shanghai", "celsius", "METAR ZSPD (Shanghai Pudong)"),
        "seoul": (37.4602, 126.4407, "Asia/Seoul", "celsius", "METAR RKSI (Seoul Incheon)"),
        "tokyo": (35.5494, 139.7798, "Asia/Tokyo", "celsius", "METAR RJTT (Tokyo Haneda)"),
        "toronto": (43.6777, -79.6248, "America/Toronto", "celsius", "METAR CYYZ (Toronto Pearson)"),
        "buenos aires": (-34.5592, -58.4156, "America/Argentina/Buenos_Aires", "celsius", "METAR SABE (Buenos Aires)"),
        "ankara": (40.1281, 32.9951, "Europe/Istanbul", "celsius", "METAR LTAC (Ankara Esenboga)"),
        "sao paulo": (-23.4356, -46.4731, "America/Sao_Paulo", "celsius", "METAR SBGR (Sao Paulo Guarulhos)"),
        "mexico city": (19.4361, -99.0719, "America/Mexico_City", "celsius", "METAR MMMX (Mexico City Intl)"),
        "wellington": (-41.3272, 174.8053, "Pacific/Auckland", "celsius", "METAR NZWN (Wellington Intl)"),
        "shenzhen": (22.6393, 113.8107, "Asia/Shanghai", "celsius", "METAR ZGSZ (Shenzhen Bao'an)"),
        "lucknow": (26.7606, 80.8893, "Asia/Kolkata", "celsius", "METAR VILK (Lucknow Airport)"),
        "warsaw": (52.1657, 20.9671, "Europe/Warsaw", "celsius", "METAR EPWA (Warsaw Chopin Airport)"),
        "madrid": (40.4719, -3.5626, "Europe/Madrid", "celsius", "METAR LEMD (Madrid-Barajas)"),
        "helsinki": (60.3172, 24.9633, "Europe/Helsinki", "celsius", "METAR EFHK (Helsinki-Vantaa Airport)"),
        "qingdao": (36.3619, 120.0883, "Asia/Shanghai", "celsius", "METAR ZSQD (Qingdao Jiaodong)"),
        "singapore": (1.368, 103.982, "Asia/Singapore", "celsius", "METAR WSSS (Singapore Changi)"),
        "chongqing": (29.718, 106.639, "Asia/Shanghai", "celsius", "METAR ZUCK (Chongqing Jiangbei)"),
        "karachi": (24.9065, 67.1608, "Asia/Karachi", "celsius", "METAR OPKC (Karachi Jinnah Intl)"),
        "tel aviv": (32.0055, 34.8854, "Asia/Jerusalem", "celsius", "METAR LLBG (Tel Aviv Ben Gurion)"),
    }

    MONTHS = {
        "january": 1, "february": 2, "march": 3, "april": 4, "may": 5, "june": 6,
        "july": 7, "august": 8, "september": 9, "october": 10, "november": 11, "december": 12,
    }

    def __init__(self) -> None:
        self._cache: Dict[str, Dict[str, float]] = {}
        self._min_cache: Dict[str, Dict[str, float]] = {}
        self._load_custom_stations()

    def _load_custom_stations(self) -> None:
        import json
        from pathlib import Path
        custom_path = Path(__file__).resolve().parent / "data" / "custom_stations.json"
        if custom_path.exists():
            try:
                raw = json.loads(custom_path.read_text(encoding="utf-8"))
                for city_k, val in raw.items():
                    norm_k = city_k.lower().strip()
                    if norm_k not in self.STATIONS and isinstance(val, list) and len(val) == 5:
                        self.STATIONS[norm_k] = (
                            float(val[0]), float(val[1]), str(val[2]), str(val[3]), str(val[4])
                        )
            except Exception:
                pass

    def _get_daily_max_forecasts(self, city_key: str, want_min: bool = False) -> Optional[Dict[str, float]]:
        target_cache = self._min_cache if want_min else self._cache
        if city_key in target_cache:
            return target_cache[city_key]
        lat, lon, tz, unit, _ = self.STATIONS[city_key]
        url = (
            f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}"
            f"&daily=temperature_2m_max,temperature_2m_min&temperature_unit={unit}"
            f"&timezone={urllib.parse.quote(tz)}&forecast_days=7&past_days=1"
        )
        try:
            data = fetch_standard_url(url, timeout=8.0)
            daily = data.get("daily", {})
            times = daily.get("time", [])
            temps_max = daily.get("temperature_2m_max", [])
            temps_min = daily.get("temperature_2m_min", [])
            self._cache[city_key] = {str(t): float(v) for t, v in zip(times, temps_max) if v is not None}
            if temps_min:
                self._min_cache[city_key] = {str(t): float(v) for t, v in zip(times, temps_min) if v is not None}
            return self._min_cache.get(city_key) if want_min else self._cache[city_key]
        except Exception:
            return None

    def evaluate(self, market: MarketInfo) -> Optional[EvaluationResult]:
        q_lower = market.question.lower()
        is_lowest = "lowest temperature" in q_lower
        if "highest temperature" not in q_lower and not is_lowest:
            return None

        matched_city = None
        for city in self.STATIONS:
            if city in q_lower:
                matched_city = city
                break
        if not matched_city:
            return None

        # Extract date (e.g., "on October 13", "on January 5, 2027")
        date_match = re.search(
            r"on\s+(january|february|march|april|may|june|july|august|september|october|november|december)\s+(\d{1,2})(?:,?\s*(\d{4}))?",
            q_lower,
        )
        if not date_match:
            return None

        month_num = self.MONTHS[date_match.group(1)]
        day_num = int(date_match.group(2))
        explicit_year = date_match.group(3)
        now_utc = datetime.now(timezone.utc)
        if explicit_year:
            year_num = int(explicit_year)
        else:
            year_num = now_utc.year
            # Year rollover guard: if target month is far earlier than current month, target is in next year
            if month_num < now_utc.month and (now_utc.month - month_num) >= 6:
                year_num += 1
        target_date_str = f"{year_num:04d}-{month_num:02d}-{day_num:02d}"

        forecasts = self._get_daily_max_forecasts(matched_city, want_min=is_lowest)
        if not forecasts or target_date_str not in forecasts:
            return None

        forecast_max = forecasts[target_date_str]
        _, _, _, unit, station_name = self.STATIONS[matched_city]
        unit_sym = "°F" if unit == "fahrenheit" else "°C"

        # Realistic meteorological uncertainty between gridded NWP model and airport METAR thermometer:
        # Minimum ~1.5°C (2.7°F) for same-day, scaling up for longer lead times and complex terrain
        base_sd = 3.1 if unit == "fahrenheit" else 1.75
        if matched_city in ("mexico city", "ankara", "sao paulo"):
            base_sd *= 1.15
        lead_factor = min(max(market.hours_to_close / 24.0, 0.85), 1.8)
        sd = base_sd * lead_factor

        # Parse temperature bracket from question
        # Pattern 1: "between 84-85°F" or "between 84 and 85°F"
        range_m = re.search(r"between\s+(-?\d+)\s*(?:-|and|to)\s*(-?\d+)\s*°?[fc]", q_lower)
        # Pattern 2: "be 26°C or below" / "be 80°F or lower"
        below_m = re.search(r"(-?\d+)\s*°?[fc]\s+or\s+(?:below|lower|less)", q_lower)
        # Pattern 3: "be 30°C or higher" / "be 90°F or above"
        above_m = re.search(r"(-?\d+)\s*°?[fc]\s+or\s+(?:higher|above|more)", q_lower)
        # Pattern 4: single degree "be 26°C on"
        exact_m = re.search(r"be\s+(-?\d+)\s*°?[fc]\s+on", q_lower)

        if range_m:
            low_b = float(range_m.group(1)) - 0.5
            high_b = float(range_m.group(2)) + 0.5
            p_raw = norm_cdf((high_b - forecast_max) / sd) - norm_cdf((low_b - forecast_max) / sd)
            bracket_str = f"[{range_m.group(1)}, {range_m.group(2)}]{unit_sym}"
            # Safety Filter: skip narrow range near the forecast mean
            if abs(forecast_max - 0.5 * (low_b + high_b)) < 4.0:
                return None
        elif below_m:
            high_b = float(below_m.group(1)) + 0.5
            p_raw = norm_cdf((high_b - forecast_max) / sd)
            bracket_str = f"<={below_m.group(1)}{unit_sym}"
        elif above_m:
            low_b = float(above_m.group(1)) - 0.5
            p_raw = 1.0 - norm_cdf((low_b - forecast_max) / sd)
            bracket_str = f">={above_m.group(1)}{unit_sym}"
        elif exact_m:
            val = float(exact_m.group(1))
            low_b, high_b = val - 0.5, val + 0.5
            p_raw = norm_cdf((high_b - forecast_max) / sd) - norm_cdf((low_b - forecast_max) / sd)
            bracket_str = f"{val:.0f}{unit_sym} (±0.5)"
            # Safety Filter: skip narrow single degree near the forecast mean
            if abs(forecast_max - val) < 4.0:
                return None
        else:
            return None

        p_raw = min(max(p_raw, 0.01), 0.99)
        mkt_prior = market.gamma_prices[0] if market.gamma_prices else 0.5
        p_yes = calibrate_probability(p_raw, mkt_prior, oracle_weight=0.80)
        temp_label = "Min" if is_lowest else "Max"
        rationale = (
            f"Station {station_name} ({target_date_str}): Model {temp_label}={forecast_max:.1f}{unit_sym} "
            f"(±{sd:.1f}{unit_sym}), Target={bracket_str} => RawP={p_raw*100:.1f}%, Calibrated(0.80x)={p_yes*100:.1f}%"
        )

        return EvaluationResult(
            market_id=market.id,
            question=market.question,
            category="Weather",
            oracle_used="AirportMeteorologicalModel",
            official_source=station_name,
            p_yes=round(p_yes, 4),
            p_no=round(1.0 - p_yes, 4),
            confidence=0.85,
            rationale=rationale,
            supporting_data={
                "station": station_name,
                "target_date": target_date_str,
                "forecast_max": forecast_max,
                "std_dev": round(sd, 2),
                "raw_p_yes": round(p_raw, 4),
                "bracket": bracket_str,
            },
        )




def is_esports_market(market: MarketInfo) -> bool:
    """
    Detects whether a market is an esports event (CS2, Dota 2, LoL, etc.).
    Esports favorites have frequent upset rates (15-20%), so public consensus
    often overvalues favorites at 88c-92c.
    """
    q = (market.question or "").lower()
    src = (market.resolution_source or "").lower()
    esports_keywords = (
        "counter-strike", "cs2", "cs:go", "csgo", "dota", "dota 2",
        "league of legends", "lol", "valorant", "overwatch", "starcraft",
        "rainbow six", "r6 siege", "blast rivals", "esl pro", "hltv",
        "liquipedia", "vlr.gg", "pgl major", "pgl",
    )
    return any(re.search(rf"\b{re.escape(k)}\b", q) or re.search(rf"\b{re.escape(k)}\b", src) for k in esports_keywords)


class NewsAndOrderbookOracle:
    """
    Combines live News/Search headlines (freshness & authority weighted) with
    CLOB Order Book depth imbalance and Gamma-vs-CLOB divergence for general events.
    """

    AUTHORITY_SOURCES = {
        "reuters", "associated press", "ap news", "bloomberg", "bbc", "financial times",
        "wall street journal", "cnbc", "espn", "the athletic", "sky sports", "coindesk",
        "politico", "axios", "nytimes", "the guardian", "al jazeera", "forbes",
    }

    POSITIVE_WORDS = {
        "win", "wins", "won", "victory", "confirmed", "approved", "passes", "passed",
        "surge", "surges", "rally", "agreemement", "reached", "signed", "extends",
        "continues", "leads", "leading", "dominant", "clear", "official", "announces",
    }

    NEGATIVE_WORDS = {
        "lose", "loses", "lost", "defeat", "rejected", "fails", "failed", "collapsed",
        "denied", "denies", "postponed", "canceled", "injured", "out", "unlikely",
        "doubt", "violation", "broken", "ends", "halted", "crash", "drops",
    }

    def _extract_search_query(self, question: str) -> str:
        cleaned = re.sub(r"^(Will|Does|Is|Can|Who will win)\s+", "", question, flags=re.IGNORECASE)
        cleaned = re.sub(r"\?$", "", cleaned)
        cleaned = re.sub(r"\bon\s+202\d-\d{2}-\d{2}\b", "", cleaned)
        words = cleaned.split()
        return " ".join(words[:7])

    def fetch_news_sentiment(self, query: str) -> Tuple[float, int, List[str]]:
        """
        Fetches fresh Google News RSS items (last 24h) for `query`.
        Returns (sentiment_score [-1..+1], article_count, top_headlines).
        """
        url = (
            f"https://news.google.com/rss/search?q={urllib.parse.quote(query + ' when:2d')}"
            f"&hl=en-US&gl=US&ceid=US:en"
        )
        try:
            xml_text = fetch_standard_url(url, timeout=7.0, as_json=False)
            root = ET.fromstring(xml_text)
            items = root.findall(".//item")[:12]
            if not items:
                return 0.0, 0, []

            total_weight = 0.0
            weighted_score = 0.0
            headlines: List[str] = []

            for item in items:
                title = (item.findtext("title") or "").strip()
                source = (item.findtext("source") or "").strip().lower()
                if not title:
                    continue
                if len(headlines) < 3:
                    headlines.append(title[:110])

                # Authority weight
                weight = 1.6 if any(auth in source for auth in self.AUTHORITY_SOURCES) else 1.0
                words = set(re.findall(r"[a-z]+", title.lower()))
                pos = len(words & self.POSITIVE_WORDS)
                neg = len(words & self.NEGATIVE_WORDS)
                if pos > 0 or neg > 0:
                    item_score = (pos - neg) / (pos + neg)
                    weighted_score += item_score * weight
                    total_weight += weight

            net_sentiment = (weighted_score / total_weight) if total_weight > 0 else 0.0
            return net_sentiment, len(items), headlines
        except Exception:
            return 0.0, 0, []

    def evaluate_with_orderbook(
        self,
        market: MarketInfo,
        bids: List[Tuple[float, float]],
        asks: List[Tuple[float, float]],
    ) -> Optional[EvaluationResult]:
        # Sports and Esports outcomes must never be evaluated solely via local Polymarket book depth
        if market.category == "Sports" or is_esports_market(market):
            return None

        if not bids or not asks:
            return None

        best_bid = bids[0][0]
        best_ask = asks[0][0]
        midpoint = 0.5 * (best_bid + best_ask)
        spread = best_ask - best_bid

        # Ignore extreme 99.5%+ or 0.5%- dead markets or super wide spread > 6%
        if midpoint < 0.04 or midpoint > 0.96 or spread > 0.06:
            return None

        # Calculate near-touch Order Book Imbalance (top 4 levels within 3.5 cents of touch)
        bid_depth_usdc = sum(p * s for p, s in bids[:4] if best_bid - p <= 0.035)
        ask_depth_usdc = sum(p * s for p, s in asks[:4] if p - best_ask <= 0.035)
        total_near_depth = bid_depth_usdc + ask_depth_usdc
        if total_near_depth < 1500:
            return None

        # Imbalance in [-1, +1]: +1 means massive bid wall (buying pressure), -1 means massive ask wall
        obi = (bid_depth_usdc - ask_depth_usdc) / total_near_depth

        # Also calculate Micro-price (volume-weighted touch price)
        top_bid_p, top_bid_s = bids[0]
        top_ask_p, top_ask_s = asks[0]
        micro_price = (top_bid_p * top_ask_s + top_ask_p * top_bid_s) / (top_bid_s + top_ask_s)

        # Fetch news sentiment for this event
        query = self._extract_search_query(market.question)
        sentiment, news_count, headlines = self.fetch_news_sentiment(query)

        # Combine Order Book Imbalance + News Sentiment + Gamma-vs-CLOB lead-lag
        # Only generate a strong >8pp signal when BOTH microstructure (strong OBI >= 0.45)
        # AND news/momentum align. Unconfirmed OBI is damped to max ±2.5 pp to prevent orderbook spoofing.
        shift = 0.0
        reasons = []

        if abs(obi) >= 0.40:
            obi_multiplier = 0.075 if (news_count >= 2 and abs(sentiment) >= 0.15) else 0.025
            obi_shift = obi * obi_multiplier
            shift += obi_shift
            reasons.append(
                f"CLOB near-touch depth imbalance OBI={obi:+.2f} "
                f"(BidDepth=${bid_depth_usdc:,.0f} vs AskDepth=${ask_depth_usdc:,.0f}, mult={obi_multiplier})"
            )

        if news_count >= 3 and abs(sentiment) >= 0.20:
            news_shift = sentiment * 0.055  # up to ±5.5 pp from authoritative news consensus
            shift += news_shift
            reasons.append(
                f"News sentiment={sentiment:+.2f} ({news_count} articles; top: '{headlines[0] if headlines else ''}')"
            )

        if abs(shift) < 0.04:
            return None

        p_yes = min(max(midpoint + shift, 0.02), 0.98)

        return EvaluationResult(
            market_id=market.id,
            question=market.question,
            category=market.category,
            oracle_used="NewsAndCLOBMicrostructure",
            official_source=market.resolution_source,
            p_yes=round(p_yes, 4),
            p_no=round(1.0 - p_yes, 4),
            confidence=round(min(0.55 + abs(shift) * 2.5, 0.85), 2),
            rationale=" | ".join(reasons),
            supporting_data={
                "midpoint": midpoint,
                "micro_price": round(micro_price, 4),
                "obi": round(obi, 3),
                "bid_depth_usdc": round(bid_depth_usdc, 2),
                "ask_depth_usdc": round(ask_depth_usdc, 2),
                "news_sentiment": round(sentiment, 3),
                "news_count": news_count,
                "headlines": headlines,
            },
        )




class HighConvictionFactOracle:
    """
    Strategy 2: High-Conviction Fact & Resolution Harvester.
    Identifies high-probability events (>= 92%) trading at an attractive discount in the CLOB book:
    1. Sports exact scores (empirical frequency < 1.5% -> NO >= 98.5%)
    2. Sports heavy handicap spreads (-3.5+ -> NO >= 97.5%)
    3. Sports lopsided no-draw in dominant matchups (NO >= 96.5%)
    4. Geopolitics: Active ceasefires holding with short horizons (<= 72h -> YES >= 97.5%)
    5. Macro: Federal Reserve funds rate hold consensus and Central Bank hike cycles (NO on cut >= 97%)
    6. High market consensus: Mature markets with <= 48h to close, deep liquidity and p >= 90% (>= 96.5%)
    """

    def evaluate(self, market: MarketInfo) -> Optional[EvaluationResult]:
        q_lower = market.question.lower()
        if not market.gamma_prices or len(market.gamma_prices) < 2:
            return None

        p_yes_mkt, p_no_mkt = market.gamma_prices[0], market.gamma_prices[1]

        # 1. Sports: Improbable exact scores (strictly 5+ total goals or 4+ by one side;
        #    3-1 / 3-0 occur too frequently in mismatch matches like Inter/Barcelona)
        if "exact score" in q_lower:
            score_m = re.search(r"(\d+)\s*-\s*(\d+)", q_lower)
            if score_m:
                g1, g2 = int(score_m.group(1)), int(score_m.group(2))
                if (g1 + g2 >= 5) or (g1 >= 4 or g2 >= 4):
                    p_no = 0.985
                    return EvaluationResult(
                        market_id=market.id,
                        question=market.question,
                        category="Sports",
                        oracle_used="SportsExactScoreBaseRateOracle",
                        official_source=market.resolution_source or "Official Match Scoreboard",
                        p_yes=round(1.0 - p_no, 4),
                        p_no=round(p_no, 4),
                        confidence=0.95,
                        rationale=f"Base Rate: Improbable exact score {g1}-{g2} (< 1.5% frequency)",
                    )

        # 2. Sports: Heavy underdog / draw
        if market.category == "Sports":
            if "spread:" in q_lower and ("-3.5" in q_lower or "-4.5" in q_lower):
                # Severe handicap (-3.5 / -4.5) is only improbable in low-scoring sports (soccer/hockey).
                # In NFL/NBA/NCAAF/NCAAB, -3.5/-4.5 points is a single score (field goal / 2-pointer), never 97.5% improbable.
                league_cues = (
                    "nfl", "nba", "wnba", "mlb", "ncaa", "ncaaf", "ncaab",
                    "cfb", "cbb", "college football", "college basketball",
                )
                high_scoring_team_cues = (
                    "steelers", "commanders", "chiefs", "bills", "dolphins", "eagles", "cowboys",
                    "ravens", "49ers", "packers", "lions", "cardinals", "jets", "giants",
                    "patriots", "bears", "broncos", "raiders", "seahawks", "rams", "texans",
                    "colts", "jaguars", "titans", "bengals", "browns", "falcons", "panthers",
                    "saints", "buccaneers", "vikings", "chargers",
                    "hawks", "celtics", "nets", "hornets", "bulls", "cavaliers", "mavericks",
                    "nuggets", "pistons", "warriors", "rockets", "pacers", "clippers", "lakers",
                    "grizzlies", "heat", "bucks", "timberwolves", "pelicans", "knicks", "thunder",
                    "magic", "76ers", "sixers", "suns", "trail blazers", "blazers", "kings",
                    "spurs", "raptors", "jazz", "wizards",
                )
                spread_context = f"{q_lower} {(market.slug or '').lower()} {(market.description or '').lower()}"
                is_high_scoring = (
                    any(re.search(rf"\b{re.escape(k)}\b", spread_context) for k in league_cues)
                    or any(re.search(rf"\b{re.escape(k)}\b", q_lower) for k in high_scoring_team_cues)
                )
                if not is_high_scoring and p_no_mkt >= 0.85:
                    p_no = 0.975
                    return EvaluationResult(
                        market_id=market.id,
                        question=market.question,
                        category="Sports",
                        oracle_used="SportsHeavyHandicapOracle",
                        official_source=market.resolution_source or "Official Match Result",
                        p_yes=round(1.0 - p_no, 4),
                        p_no=round(p_no, 4),
                        confidence=0.92,
                        rationale="Heavy handicap spread (-3.5+) is historically improbable",
                    )
            if (
                (" vs. " in q_lower or " vs " in q_lower)
                and "draw" in q_lower
                and not any(ht in q_lower for ht in ("halftime", "half time", "1st half", "2nd half"))
                and p_no_mkt >= 0.88
                and market.hours_to_close <= 24.0
            ):
                p_no = 0.965
                return EvaluationResult(
                    market_id=market.id,
                    question=market.question,
                    category="Sports",
                    oracle_used="SportsLopsidedNoDrawOracle",
                    official_source=market.resolution_source or "Official Match Result",
                    p_yes=round(1.0 - p_no, 4),
                    p_no=round(p_no, 4),
                    confidence=0.92,
                    rationale=f"Lopsided match no-draw consensus with {market.hours_to_close:.1f}h left",
                )

        # 3. Geopolitics: Ceasefire continuation
        if "ceasefire continues through" in q_lower and market.hours_to_close <= 72.0:
            if p_yes_mkt >= 0.88:
                p_yes = min(p_yes_mkt + 0.035, 0.98)
                return EvaluationResult(
                    market_id=market.id,
                    question=market.question,
                    category="Geopolitics",
                    oracle_used="GeopoliticsStatusQuoOracle",
                    official_source=market.resolution_source or "Official International Monitoring",
                    p_yes=round(p_yes, 4),
                    p_no=round(1.0 - p_yes, 4),
                    confidence=0.93,
                    rationale=f"Ceasefire holding within {market.hours_to_close:.1f}h deadline",
                )

        # 4. Macro: Interest rates
        if "interest rate" in q_lower and "no change" in q_lower and market.hours_to_close <= 240.0:
            if p_yes_mkt >= 0.85:
                p_yes = min(p_yes_mkt + 0.045, 0.965)
                return EvaluationResult(
                    market_id=market.id,
                    question=market.question,
                    category="Macro",
                    oracle_used="MacroInterestRateConsensusOracle",
                    official_source=market.resolution_source or "Federal Reserve FOMC Statement",
                    p_yes=round(p_yes, 4),
                    p_no=round(1.0 - p_yes, 4),
                    confidence=0.91,
                    rationale=f"Fed rate freeze consensus ({p_yes_mkt*100:.1f}%) with {market.hours_to_close:.1f}h to close",
                )
        if "bank of russia decrease the key rate" in q_lower:
            p_no = 0.970
            return EvaluationResult(
                market_id=market.id,
                question=market.question,
                category="Macro",
                oracle_used="MacroInterestRateConsensusOracle",
                official_source=market.resolution_source or "Bank of Russia Official Release",
                p_yes=round(1.0 - p_no, 4),
                p_no=round(p_no, 4),
                confidence=0.94,
                rationale="Russian CB rate cut impossible in current inflation & rate-hike environment",
            )

        # 5. General High-Consensus Events (p >= 0.90, short horizon <= 48h, liq >= $8k, vol >= $15k)
        if market.hours_to_close <= 48.0 and market.liquidity_usd >= 8000.0 and market.volume_24h_usd >= 15000.0:
            is_esports = is_esports_market(market)
            if p_yes_mkt >= 0.90:
                p_yes = min(p_yes_mkt, 0.84) if is_esports else min(p_yes_mkt + 0.035, 0.985)
                oracle_label = "EsportsDiscountedConsensusOracle" if is_esports else "MatureMarketConsensusOracle"
                rationale_text = (
                    f"Esports consensus capped at {p_yes*100:.1f}% (upset discount) with {market.hours_to_close:.1f}h of expiry"
                    if is_esports
                    else f"High market consensus YES ({p_yes_mkt*100:.1f}%) within {market.hours_to_close:.1f}h of expiry"
                )
                return EvaluationResult(
                    market_id=market.id,
                    question=market.question,
                    category=market.category,
                    oracle_used=oracle_label,
                    official_source=market.resolution_source or "Polymarket UMA Oracle",
                    p_yes=round(p_yes, 4),
                    p_no=round(1.0 - p_yes, 4),
                    confidence=0.84 if is_esports else 0.92,
                    rationale=rationale_text,
                )
            elif p_no_mkt >= 0.90:
                p_no = min(p_no_mkt, 0.84) if is_esports else min(p_no_mkt + 0.035, 0.985)
                oracle_label = "EsportsDiscountedConsensusOracle" if is_esports else "MatureMarketConsensusOracle"
                rationale_text = (
                    f"Esports consensus capped at {p_no*100:.1f}% (upset discount) with {market.hours_to_close:.1f}h of expiry"
                    if is_esports
                    else f"High market consensus NO ({p_no_mkt*100:.1f}%) within {market.hours_to_close:.1f}h of expiry"
                )
                return EvaluationResult(
                    market_id=market.id,
                    question=market.question,
                    category=market.category,
                    oracle_used=oracle_label,
                    official_source=market.resolution_source or "Polymarket UMA Oracle",
                    p_yes=round(1.0 - p_no, 4),
                    p_no=round(p_no, 4),
                    confidence=0.84 if is_esports else 0.92,
                    rationale=rationale_text,
                )

        return None


class SportsOddsOracle:
    """
    External Bookmaker Odds Oracle for Sports (2-way Moneylines, 3-way Soccer Match Winners, Draws).
    1. If THE_ODDS_API_KEY env var is set, queries sharp Pinnacle/Betfair lines (cached 30 min).
    2. Otherwise uses the free public ESPN Scoreboard API (DraftKings lines, cached 10 min).
    Removes bookmaker vig (additive normalization) and only evaluates pre-game events (`state == 'pre'`).
    """

    ESPN_ENDPOINTS: Tuple[Tuple[str, str], ...] = (
        ("nba", "https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard"),
        ("nfl", "https://site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard"),
        ("nhl", "https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/scoreboard"),
        ("ncaab", "https://site.api.espn.com/apis/site/v2/sports/basketball/mens-college-basketball/scoreboard?groups=50&limit=300"),
        ("ncaaf", "https://site.api.espn.com/apis/site/v2/sports/football/college-football/scoreboard?groups=80&limit=300"),
        ("epl", "https://site.api.espn.com/apis/site/v2/sports/soccer/eng.1/scoreboard"),
        ("laliga", "https://site.api.espn.com/apis/site/v2/sports/soccer/esp.1/scoreboard"),
        ("bundesliga", "https://site.api.espn.com/apis/site/v2/sports/soccer/ger.1/scoreboard"),
        ("seriea", "https://site.api.espn.com/apis/site/v2/sports/soccer/ita.1/scoreboard"),
        ("ligue1", "https://site.api.espn.com/apis/site/v2/sports/soccer/fra.1/scoreboard"),
        ("eredivisie", "https://site.api.espn.com/apis/site/v2/sports/soccer/ned.1/scoreboard"),
        ("por_1", "https://site.api.espn.com/apis/site/v2/sports/soccer/por.1/scoreboard"),
        ("tur_1", "https://site.api.espn.com/apis/site/v2/sports/soccer/tur.1/scoreboard"),
        ("usa_1", "https://site.api.espn.com/apis/site/v2/sports/soccer/usa.1/scoreboard"),
        ("aus_1", "https://site.api.espn.com/apis/site/v2/sports/soccer/aus.1/scoreboard"),
        ("ucl", "https://site.api.espn.com/apis/site/v2/sports/soccer/uefa.champions/scoreboard"),
        ("uel", "https://site.api.espn.com/apis/site/v2/sports/soccer/uefa.europa/scoreboard"),
        ("uecl", "https://site.api.espn.com/apis/site/v2/sports/soccer/uefa.europa.conf/scoreboard"),
        ("eng_2", "https://site.api.espn.com/apis/site/v2/sports/soccer/eng.2/scoreboard"),
        ("eng_fa", "https://site.api.espn.com/apis/site/v2/sports/soccer/eng.fa/scoreboard"),
        ("eng_league_cup", "https://site.api.espn.com/apis/site/v2/sports/soccer/eng.league_cup/scoreboard"),
        ("dfb_pokal", "https://site.api.espn.com/apis/site/v2/sports/soccer/ger.dfb_pokal/scoreboard"),
        ("ita_coppa", "https://site.api.espn.com/apis/site/v2/sports/soccer/ita.coppa_italia/scoreboard"),
        ("esp_copa", "https://site.api.espn.com/apis/site/v2/sports/soccer/esp.copa_del_rey/scoreboard"),
        ("sco_1", "https://site.api.espn.com/apis/site/v2/sports/soccer/sco.1/scoreboard"),
        ("bra_1", "https://site.api.espn.com/apis/site/v2/sports/soccer/bra.1/scoreboard"),
        ("ksa_1", "https://site.api.espn.com/apis/site/v2/sports/soccer/ksa.1/scoreboard"),
        ("esp_2", "https://site.api.espn.com/apis/site/v2/sports/soccer/esp.2/scoreboard"),
        ("ger_2", "https://site.api.espn.com/apis/site/v2/sports/soccer/ger.2/scoreboard"),
        ("ita_2", "https://site.api.espn.com/apis/site/v2/sports/soccer/ita.2/scoreboard"),
        ("fra_2", "https://site.api.espn.com/apis/site/v2/sports/soccer/fra.2/scoreboard"),
        ("ned_2", "https://site.api.espn.com/apis/site/v2/sports/soccer/ned.2/scoreboard"),
        ("bel_1", "https://site.api.espn.com/apis/site/v2/sports/soccer/bel.1/scoreboard"),
        ("aut_1", "https://site.api.espn.com/apis/site/v2/sports/soccer/aut.1/scoreboard"),
        ("gre_1", "https://site.api.espn.com/apis/site/v2/sports/soccer/gre.1/scoreboard"),
        ("mex_1", "https://site.api.espn.com/apis/site/v2/sports/soccer/mex.1/scoreboard"),
        ("nor_1", "https://site.api.espn.com/apis/site/v2/sports/soccer/nor.1/scoreboard"),
    )
    ODDS_API_SPORTS: Tuple[str, ...] = (
        "basketball_nba", "americanfootball_nfl", "soccer_epl",
    )

    def __init__(
        self,
        cache_ttl_sec: int = 600,
        odds_api_cache_path: Optional[Path] = None,
        odds_api_sports: Optional[Tuple[str, ...]] = None,
    ) -> None:
        self.cache_ttl_sec = cache_ttl_sec
        self._espn_cache: Tuple[float, List[Dict[str, Any]]] = (0.0, [])
        self._odds_api_cache: Tuple[float, List[Dict[str, Any]]] = (0.0, [])
        self._odds_api_cache_path = odds_api_cache_path or (
            Path(__file__).resolve().parent / "data" / "odds_api_cache.json"
        )
        self.odds_api_sports = odds_api_sports if odds_api_sports is not None else self.ODDS_API_SPORTS

    @staticmethod
    def american_to_prob(odds_val: Any) -> Optional[float]:
        """Converts American odds (e.g. -174, '+204') to raw implied probability."""
        try:
            s = str(odds_val).strip().upper()
            if s in ("", "NONE", "NULL", "EVEN"):
                return 0.5 if s == "EVEN" else None
            o = float(s.replace("+", ""))
            if o == 0:
                return None
            return (-o) / (-o + 100.0) if o < 0 else 100.0 / (o + 100.0)
        except Exception:
            return None

    _TEAM_CHAR_TRANSLIT = str.maketrans({
        "ø": "o", "Ø": "O",
        "ł": "l", "Ł": "L",
        "đ": "d", "Đ": "D",
        "ð": "d", "Ð": "D",
        "þ": "th", "Þ": "Th",
        "æ": "ae", "Æ": "AE",
        "œ": "oe", "Œ": "OE",
        "ß": "ss",
    })

    _TEAM_TOKEN_ALIASES: Dict[str, str] = {
        "hamburger": "hamburg",
        "qadisiyah": "qadsiah",
        "qadisiya": "qadsiah",
        "munchen": "munich",
        "nurnberg": "nuremberg",
    }

    _GENERIC_SINGLE_ALIAS_TOKENS: frozenset = frozenset({
        "athletic", "atletico", "united", "city", "real", "sporting", "deportivo",
        "racing", "central", "inter", "dynamo", "rovers", "wanderers", "rangers",
        "town", "albion", "olympic", "olympique", "royal", "union", "nacional",
        "independiente", "america", "republic", "state", "tech", "saudi",
        "al", "el", "la", "las", "los", "le", "de", "del", "di", "da", "do", "du",
        "san", "santa", "saint", "st", "new", "north", "south", "west", "east",
        "milan", "madrid", "manchester", "bristol", "sheffield", "munich", "brugge",
        "paris", "london", "miami", "chicago", "boston", "houston", "dallas",
        "detroit", "atlanta", "seattle", "denver", "phoenix", "philadelphia",
        "toronto", "melbourne", "sydney",
    })

    _SINGLE_TOKEN_MASCOTS: frozenset = frozenset({
        "jets", "bears", "tigers", "eagles", "hawks", "wolves", "lions",
        "bulldogs", "wildcats", "cardinals", "knights", "hornets", "wizards",
        "warriors", "cavaliers", "aggies", "broncos", "giants", "kings",
        "panthers", "cougars", "rebels", "braves", "blues", "reds", "falcons",
        "browns", "bruins", "devils", "flames", "oilers", "sharks", "stars",
        "ducks", "senators", "predators", "raiders", "chargers", "rams",
        "vikings", "saints", "jaguars", "titans", "texans", "colts", "bills",
        "dolphins", "patriots", "steelers", "ravens", "bengals", "cowboys",
        "commanders", "packers", "buccaneers", "seahawks", "49ers", "bobcats",
        "spartans", "trojans", "mustangs", "pirates", "mountaineers", "huskies",
        "gators", "seminoles", "hurricanes",
    })

    _DISALLOWED_SUBSET_EXTRA_TOKENS: frozenset = frozenset({
        "jets", "city", "united", "rovers", "athletic", "wanderers", "rangers",
        "town", "albion", "state", "tech", "miami", "wednesday", "women",
        "cercle", "u21", "u19", "ii", "b",
    })

    @classmethod
    def _norm_team(cls, name: str) -> str:
        """Normalizes team names for cross-platform matching (Polymarket <-> ESPN/OddsAPI)."""
        s = name.translate(cls._TEAM_CHAR_TRANSLIT)
        s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode("ascii").lower()
        s = re.sub(r"\b([a-z])\.([a-z])\.?", r"\1\2", s)
        s = re.sub(r"[^a-z0-9\s]", " ", s)
        s = re.sub(r"\b(fc|cf|sc|ac|afc|rc|rcd|cd|ud|ssc|sk|fk|sv|sg|tsv|vfb|vfl|fsv|spvgg|sbv|as|ss|sl|ca|tc|nk|gnk|bsc|club)\b", " ", s)
        tokens = [cls._TEAM_TOKEN_ALIASES.get(tok, tok) for tok in s.split()]
        return " ".join(tokens)

    @classmethod
    def _team_matches(cls, query_team: str, candidate_names: List[str]) -> bool:
        """True if `query_team` clearly identifies any of `candidate_names`."""
        q_norm = cls._norm_team(query_team)
        if not q_norm or len(q_norm) < 2:
            return False
        q_tokens = set(q_norm.split())
        for cand in candidate_names:
            c_norm = cls._norm_team(cand)
            if not c_norm or len(c_norm) < 2:
                continue
            if q_norm == c_norm:
                return True
            if min(len(q_norm), len(c_norm)) >= 7 and (q_norm == c_norm + "i" or c_norm == q_norm + "i"):
                return True
            c_tokens = set(c_norm.split())
            if q_tokens.issubset(c_tokens):
                if len(q_tokens) == 1 and (len(q_norm) <= 3 or q_norm in cls._GENERIC_SINGLE_ALIAS_TOKENS):
                    continue
                return True
            if c_tokens.issubset(q_tokens):
                if len(c_tokens) == 1 and (
                    len(c_norm) <= 3
                    or c_norm in cls._GENERIC_SINGLE_ALIAS_TOKENS
                    or c_norm in cls._SINGLE_TOKEN_MASCOTS
                ):
                    continue
                if (q_tokens - c_tokens) & cls._DISALLOWED_SUBSET_EXTRA_TOKENS:
                    continue
                return True
        return False

    @staticmethod
    def _parse_espn_event(league: str, ev: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        comps = ev.get("competitions") or []
        if not comps:
            return None
        comp = comps[0]
        if comp.get("status", {}).get("type", {}).get("state") != "pre":
            return None
        odds_list = [item for item in (comp.get("odds") or []) if isinstance(item, dict)]
        if not odds_list:
            return None
        o = odds_list[0]

        ml = o.get("moneyline") or {}
        h_str = (
            (ml.get("home") or {}).get("close", {}).get("odds")
            or (ml.get("home") or {}).get("current", {}).get("odds")
            or (o.get("homeTeamOdds") or {}).get("moneyLine")
        )
        a_str = (
            (ml.get("away") or {}).get("close", {}).get("odds")
            or (ml.get("away") or {}).get("current", {}).get("odds")
            or (o.get("awayTeamOdds") or {}).get("moneyLine")
        )
        d_str = (
            (ml.get("draw") or {}).get("close", {}).get("odds")
            or (o.get("drawOdds") or {}).get("moneyLine")
        )

        ph_raw = SportsOddsOracle.american_to_prob(h_str)
        pa_raw = SportsOddsOracle.american_to_prob(a_str)
        if ph_raw is None or pa_raw is None:
            return None
        pd_raw = SportsOddsOracle.american_to_prob(d_str) if d_str is not None else 0.0
        if pd_raw is None:
            pd_raw = 0.0

        total_raw = ph_raw + pa_raw + pd_raw
        if total_raw <= 0:
            return None

        home_aliases: List[str] = []
        away_aliases: List[str] = []
        for side_key, target_list in (("homeTeamOdds", home_aliases), ("awayTeamOdds", away_aliases)):
            t = (o.get(side_key) or {}).get("team") or {}
            for k in ("displayName", "shortDisplayName", "name", "abbreviation"):
                if t.get(k):
                    target_list.append(str(t[k]))
        for c_team in comp.get("competitors") or []:
            t = c_team.get("team") or {}
            target_list = home_aliases if c_team.get("homeAway") == "home" else away_aliases
            for k in ("displayName", "shortDisplayName", "name", "abbreviation"):
                if t.get(k):
                    target_list.append(str(t[k]))

        if not home_aliases or not away_aliases:
            return None

        provider_name = (o.get("provider") or {}).get("displayName") or "DraftKings"
        return {
            "league": league,
            "provider": f"ESPN/{provider_name}",
            "date_iso": str(ev.get("date") or ""),
            "home_aliases": home_aliases,
            "away_aliases": away_aliases,
            "p_home": ph_raw / total_raw,
            "p_away": pa_raw / total_raw,
            "p_draw": pd_raw / total_raw,
            "vig": total_raw - 1.0,
        }

    def _fetch_espn_games(self) -> List[Dict[str, Any]]:
        now = time.time()
        now_utc = datetime.now(timezone.utc)
        if self._espn_cache[1] and (now - self._espn_cache[0]) < self.cache_ttl_sec:
            return [g for g in self._espn_cache[1] if self._is_pregame_iso(str(g.get("date_iso") or ""), now_utc)]
        d_today = now_utc.strftime("%Y%m%d")
        d_tomorrow = (now_utc + timedelta(days=1)).strftime("%Y%m%d")
        games: List[Dict[str, Any]] = []
        seen_keys = set()
        for league, url in self.ESPN_ENDPOINTS:
            # Weekly football slates use the default scoreboard; daily/soccer leagues need explicit UTC dates
            # because ESPN's default endpoint lags on yesterday's finished slate during morning UTC hours.
            sep = "&" if "?" in url else "?"
            urls = [url] if league in ("nfl", "ncaaf") else [f"{url}{sep}dates={d_today}", f"{url}{sep}dates={d_tomorrow}"]
            for target_url in urls:
                try:
                    data = fetch_standard_url(target_url, timeout=6.0, as_json=True)
                    for ev in (data or {}).get("events", []):
                        try:
                            parsed = self._parse_espn_event(league, ev)
                        except Exception:
                            continue
                        if parsed is not None:
                            if not self._is_pregame_iso(str(parsed.get("date_iso") or ""), now_utc):
                                continue
                            dedup_key = (
                                league,
                                str(ev.get("id") or f"{parsed['date_iso']}:{parsed['home_aliases'][0]}"),
                            )
                            if dedup_key not in seen_keys:
                                seen_keys.add(dedup_key)
                                games.append(parsed)
                except Exception:
                    continue
        self._espn_cache = (now, games)
        return games

    @staticmethod
    def _is_pregame_iso(date_iso: str, now_dt: datetime) -> bool:
        """True if event start timestamp is strictly in the future (or missing/unparseable)."""
        if not date_iso:
            return True
        try:
            commence_dt = datetime.fromisoformat(date_iso.replace("Z", "+00:00"))
            return commence_dt > now_dt
        except Exception:
            return True

    def _fetch_odds_api_games(self) -> List[Dict[str, Any]]:
        api_key = os.getenv("THE_ODDS_API_KEY", "").strip()
        if not api_key:
            return []
        now = time.time()
        now_dt = datetime.now(timezone.utc)
        ttl_sec = 16200  # 4.5h disk+memory TTL across 3 leagues -> ~480 calls/mo (within 500/mo free tier)
        if self._odds_api_cache[1] and (now - self._odds_api_cache[0]) < ttl_sec:
            return [g for g in self._odds_api_cache[1] if self._is_pregame_iso(str(g.get("date_iso") or ""), now_dt)]
        if self._odds_api_cache_path.exists():
            try:
                cached = json.loads(self._odds_api_cache_path.read_text(encoding="utf-8"))
                if (now - float(cached.get("fetched_at", 0.0))) < ttl_sec and isinstance(cached.get("games"), list):
                    self._odds_api_cache = (float(cached["fetched_at"]), cached["games"])
                    return [g for g in cached["games"] if self._is_pregame_iso(str(g.get("date_iso") or ""), now_dt)]
            except Exception:
                pass

        # Fetch targeted high-volume Polymarket leagues (NBA, NFL, EPL) instead of /upcoming/odds
        # so matches 6-24h out get sharp Pinnacle/Betfair lines.
        games: List[Dict[str, Any]] = []
        for sport_key in self.odds_api_sports:
            url = (
                f"https://api.the-odds-api.com/v4/sports/{sport_key}/odds/"
                f"?apiKey={urllib.parse.quote(api_key)}&regions=eu&markets=h2h"
                "&bookmakers=pinnacle,betfair_ex_eu&oddsFormat=decimal"
            )
            try:
                events = fetch_standard_url(url, timeout=8.0, as_json=True)
                if not isinstance(events, list):
                    continue
                for ev in events:
                    commence_str = str(ev.get("commence_time") or "")
                    if not self._is_pregame_iso(commence_str, now_dt):
                        continue  # Strictly pre-game only
                    home = str(ev.get("home_team") or "")
                    away = str(ev.get("away_team") or "")
                    bms = ev.get("bookmakers") or []
                    if not (home and away and bms):
                        continue
                    # Prefer Pinnacle -> Betfair -> first available
                    bm = next((b for b in bms if b.get("key") == "pinnacle"), None) or next(
                        (b for b in bms if "betfair" in str(b.get("key"))), bms[0]
                    )
                    mkt_h2h = next((m for m in bm.get("markets", []) if m.get("key") == "h2h"), None)
                    if not mkt_h2h:
                        continue
                    probs: Dict[str, float] = {}
                    for out in mkt_h2h.get("outcomes", []):
                        price = float(out.get("price") or 0.0)
                        if price > 1.0:
                            probs[str(out.get("name") or "")] = 1.0 / price
                    tot = sum(probs.values())
                    if tot <= 0 or home not in probs or away not in probs:
                        continue
                    p_draw = probs.get("Draw", 0.0) / tot
                    games.append({
                        "league": str(ev.get("sport_key") or sport_key),
                        "provider": f"TheOddsAPI/{bm.get('title', 'Sharp')}",
                        "date_iso": commence_str,
                        "home_aliases": [home],
                        "away_aliases": [away],
                        "p_home": probs[home] / tot,
                        "p_away": probs[away] / tot,
                        "p_draw": p_draw,
                        "vig": tot - 1.0,
                    })
            except Exception:
                continue

        if games:
            self._odds_api_cache = (now, games)
            try:
                self._odds_api_cache_path.parent.mkdir(parents=True, exist_ok=True)
                self._odds_api_cache_path.write_text(
                    json.dumps({"fetched_at": now, "games": games}, ensure_ascii=False),
                    encoding="utf-8",
                )
            except Exception:
                pass
        return games

    @staticmethod
    def _date_compatible(market: MarketInfo, event_date_iso: str) -> bool:
        if not event_date_iso:
            return True
        try:
            e_dt = datetime.fromisoformat(event_date_iso.replace("Z", "+00:00"))
        except Exception:
            return True
        q_date_m = re.search(r"\bon\s+(\d{4}-\d{2}-\d{2})\b", market.question, flags=re.IGNORECASE)
        if q_date_m:
            try:
                q_date = datetime.strptime(q_date_m.group(1), "%Y-%m-%d").date()
                if abs((e_dt.date() - q_date).days) > 1:
                    return False
            except Exception:
                pass
        if not market.end_date_iso:
            return True
        try:
            m_dt = datetime.fromisoformat(market.end_date_iso.replace("Z", "+00:00"))
            return abs((m_dt - e_dt).total_seconds()) <= 24 * 3600
        except Exception:
            return True

    def evaluate(self, market: MarketInfo) -> Optional[EvaluationResult]:
        """Evaluates Polymarket Sports moneyline, match winner, and draw markets vs live bookmaker odds."""
        if market.category != "Sports" or is_esports_market(market):
            return None
        q = market.question.strip()
        q_low = q.lower()
        if any(
            skip in q_low
            for skip in (
                "spread:", "exact score", "o/u ", "over/under", "handicap", "map ",
                "both teams to score", "halftime", "half time", "1st half", "2nd half",
            )
        ):
            return None

        games = self._fetch_odds_api_games() + self._fetch_espn_games()
        if not games:
            return None

        # Pattern 1: "Will <Team A> vs. <Team B> end in a draw?"
        draw_m = re.match(r"^will\s+(.+?)\s+vs\.?\s+(.+?)\s+end\s+in\s+a\s+draw\??$", q, flags=re.IGNORECASE)
        if draw_m:
            t1, t2 = draw_m.group(1).strip(), draw_m.group(2).strip()
            for g in games:
                if g["p_draw"] <= 0 or not self._date_compatible(market, g["date_iso"]):
                    continue
                if (self._team_matches(t1, g["home_aliases"]) and self._team_matches(t2, g["away_aliases"])) or (
                    self._team_matches(t1, g["away_aliases"]) and self._team_matches(t2, g["home_aliases"])
                ):
                    p_yes = round(min(max(g["p_draw"], 0.02), 0.98), 4)
                    return EvaluationResult(
                        market_id=market.id, question=market.question, category="Sports",
                        oracle_used="SportsBookmakerOddsOracle", official_source=g["provider"],
                        p_yes=p_yes, p_no=round(1.0 - p_yes, 4), confidence=0.88,
                        rationale=f"{g['provider']} de-vigged draw prob {p_yes*100:.1f}% (vig {g['vig']*100:.1f}%)",
                        supporting_data={"provider": g["provider"], "league": g["league"]},
                    )
            return None

        # Pattern 2: "Will <Team> win on YYYY-MM-DD?"
        win_m = re.match(r"^will\s+(.+?)\s+win(?:\s+on\s+\d{4}-\d{2}-\d{2})?\??$", q, flags=re.IGNORECASE)
        if win_m:
            team_q = win_m.group(1).strip()
            is_soccer_club_q = bool(
                re.search(
                    r"\b(fc|cf|sc|ac|afc|rc|rcd|cd|ud|ssc|sk|fk|sv|sg|tsv|vfb|vfl|fsv|spvgg|sbv|as|ss|sl|ca|tc|nk|gnk|bsc|club)\b",
                    team_q.lower(),
                )
            )
            for g in games:
                if not self._date_compatible(market, g["date_iso"]):
                    continue
                if is_soccer_club_q and g["p_draw"] <= 0.0:
                    continue
                if self._team_matches(team_q, g["home_aliases"]):
                    p_yes = round(min(max(g["p_home"], 0.02), 0.98), 4)
                    return EvaluationResult(
                        market_id=market.id, question=market.question, category="Sports",
                        oracle_used="SportsBookmakerOddsOracle", official_source=g["provider"],
                        p_yes=p_yes, p_no=round(1.0 - p_yes, 4), confidence=0.88,
                        rationale=f"{g['provider']} de-vigged {team_q} win {p_yes*100:.1f}% (vig {g['vig']*100:.1f}%)",
                        supporting_data={"provider": g["provider"], "league": g["league"], "has_draw": g["p_draw"] > 0.05},
                    )
                if self._team_matches(team_q, g["away_aliases"]):
                    p_yes = round(min(max(g["p_away"], 0.02), 0.98), 4)
                    return EvaluationResult(
                        market_id=market.id, question=market.question, category="Sports",
                        oracle_used="SportsBookmakerOddsOracle", official_source=g["provider"],
                        p_yes=p_yes, p_no=round(1.0 - p_yes, 4), confidence=0.88,
                        rationale=f"{g['provider']} de-vigged {team_q} win {p_yes*100:.1f}% (vig {g['vig']*100:.1f}%)",
                        supporting_data={"provider": g["provider"], "league": g["league"], "has_draw": g["p_draw"] > 0.05},
                    )
            return None

        # Pattern 3: "<Team A> vs. <Team B>" (2-way moneyline; YES = Team A, NO = Team B)
        vs_m = re.match(r"^(.+?)\s+vs\.?\s+(.+?)$", q, flags=re.IGNORECASE)
        if vs_m and ":" not in q:
            t1, t2 = vs_m.group(1).strip(), vs_m.group(2).strip()
            for g in games:
                if g["p_draw"] > 0.05 or not self._date_compatible(market, g["date_iso"]):
                    continue
                if self._team_matches(t1, g["away_aliases"]) and self._team_matches(t2, g["home_aliases"]):
                    p_yes = round(min(max(g["p_away"], 0.02), 0.98), 4)
                    p_no = round(1.0 - p_yes, 4)
                    return EvaluationResult(
                        market_id=market.id, question=market.question, category="Sports",
                        oracle_used="SportsBookmakerOddsOracle", official_source=g["provider"],
                        p_yes=p_yes, p_no=p_no, confidence=0.89,
                        rationale=f"{g['provider']} de-vigged {t1} {p_yes*100:.1f}% vs {t2} {p_no*100:.1f}%",
                        supporting_data={"provider": g["provider"], "league": g["league"]},
                    )
                if self._team_matches(t1, g["home_aliases"]) and self._team_matches(t2, g["away_aliases"]):
                    p_yes = round(min(max(g["p_home"], 0.02), 0.98), 4)
                    p_no = round(1.0 - p_yes, 4)
                    return EvaluationResult(
                        market_id=market.id, question=market.question, category="Sports",
                        oracle_used="SportsBookmakerOddsOracle", official_source=g["provider"],
                        p_yes=p_yes, p_no=p_no, confidence=0.89,
                        rationale=f"{g['provider']} de-vigged {t1} {p_yes*100:.1f}% vs {t2} {p_no*100:.1f}%",
                        supporting_data={"provider": g["provider"], "league": g["league"]},
                    )
        return None
