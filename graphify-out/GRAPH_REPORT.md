# Graph Report - Polymarket-Sim  (2026-12-13)

## Corpus Check
- 37 files · ~251,344 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 4, .db 1, .ini 1)

## Summary
- 555 nodes · 1424 edges · 34 communities (18 shown, 16 thin omitted)
- Extraction: 78% EXTRACTED · 22% INFERRED · 0% AMBIGUOUS · INFERRED: 315 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `4b0aa97b`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- oracles.py
- test_holdout_invariants.py
- TestRiskManagementV2
- SimDatabase
- MarketInfo
- AutoGovernor
- 🧠 Реестр авто-доработок и полуавтоматических решений (Auto-Governor)
- 📊 Отчёт симулятора Polymarket (Устав Grok Bot — Демо-счёт)
- README.md
- Polymarket Simulation and Agentic Market Architecture
- SportsOddsOracle
- json
- Матрица проверок риск-менеджмента (tests_risk.py)
- Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement
- .monitor_and_manage_shadow_positions
- Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса
- EvaluationResult
- oracles.py
- Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC
- polymarket_api.py
- TestShadowTrader
- .test_e2e_dual_track_execution
- TestRiskManagementV2
- ._fetch_espn_games
- NewsAndOrderbookOracle
- agyfast-rs.md
- extract_event_key
- git_sync_snapshot

## God Nodes (most connected - your core abstractions)
1. `TestRiskManagementV2` - 96 edges
2. `SimDatabase` - 85 edges
3. `MarketInfo` - 72 edges
4. `GrokCharterPaperTrader` - 67 edges
5. `SportsOddsOracle` - 31 edges
6. `AutoGovernor` - 30 edges
7. `EvaluationResult` - 23 edges
8. `generate_reports()` - 22 edges
9. `WeatherOracle` - 22 edges
10. `main()` - 22 edges

## Surprising Connections (you probably didn't know these)
- `Лестница исправления AAR (Fix Ladder)` --references--> `AutoGovernor`  [INFERRED]
  .agents/aar/checks-map.md → auto_governor.py
- `Global Constraints` --references--> `simulate_clob_sell_shares()`  [INFERRED]
  docs/superpowers/plans/2026-10-28-shadow-portfolio.md → polymarket_api.py
- `3. Реализация (How)` --references--> `AutoGovernor`  [INFERRED]
  .specs/archive/2026-10-25_risk_management_v2.md → auto_governor.py
- `Task 2: Shadow Market Evaluation & Position Lifecycle in `trader.py`` --references--> `simulate_clob_sell_shares()`  [INFERRED]
  docs/superpowers/plans/2026-10-28-shadow-portfolio.md → polymarket_api.py
- `Исправления` --references--> `main()`  [INFERRED]
  .agents/aar/runs/2026-11-10-shadow-missing-attribute-time-exit-aar.md → run_sim.py

## Import Cycles
- None detected.

## Communities (34 total, 16 thin omitted)

### Community 2 - "TestRiskManagementV2"
Cohesion: 0.11
Nodes (3): CryptoOracle, TestRiskManagementV2, _mk()

### Community 3 - "SimDatabase"
Cohesion: 0.05
Nodes (15): Ведомость, Исправления, Разбор 2026-11-07: подмена 10-минутного мониторинга уставного бота задержкой бесплатного GitHub Actions, Чем доказано, что ловится, generate_reports(), SimDatabase, Review Focus, Task 1: Shadow Portfolio Database Schema & Access Layer (+7 more)

### Community 4 - "MarketInfo"
Cohesion: 0.10
Nodes (6): HighConvictionFactOracle, is_esports_market(), MarketInfo, _mk(), _mk(), _mk()

### Community 5 - "AutoGovernor"
Cohesion: 0.09
Nodes (11): Ведомость, Исправления, Первопричина (Root Cause), Разбор 2026-11-10: троекратное дублирование уведомления об одобрении доработки #22 в Telegram, AutoGovernor, Global Constraints, Shadow Portfolio (Sandbox) Implementation Plan, main() (+3 more)

### Community 6 - "🧠 Реестр авто-доработок и полуавтоматических решений (Auto-Governor)"
Cohesion: 0.25
Nodes (7): 🛠️ История применённых авто-фиксов и одобренных правок (27), 🟡 Ожидают твоего решения (Полуавтоматический режим: 1), ⚪ Отклонённые и утратившие актуальность предложения (12), Предложение #34: Разморозка категории Crypto: стабильный плюс в песочнице ($+6.78) (`TIER_2_CALIBRATION`), 🧠 Реестр авто-доработок и полуавтоматических решений (Auto-Governor), 🧪 Результаты теневой песочницы (Shadow Sandbox), ⚙️ Текущие активные параметры риск-менеджмента

### Community 7 - "📊 Отчёт симулятора Polymarket (Устав Grok Bot — Демо-счёт)"
Cohesion: 0.29
Nodes (6): Доходность по замороженным категориям (Песочница), 📂 Открытые позиции (0 / 8), 📊 Отчёт симулятора Polymarket (Устав Grok Bot — Демо-счёт), 🔍 Последние проверенные кандидаты и фильтр стакана CLOB, 💰 Состояние виртуального портфеля, 🧪 Теневая песочница (Shadow Sandbox)

### Community 9 - "Polymarket Simulation and Agentic Market Architecture"
Cohesion: 0.33
Nodes (5): 1. Multi-Agent Role Decomposition, 2. Scraping and Resource Optimization (Obscura Integration), 3. Simulation Verification (Unlazy Integration), 4. Holdout Scenario Isolation (Judge Gate), Polymarket Simulation and Agentic Market Architecture

### Community 13 - "Матрица проверок риск-менеджмента (tests_risk.py)"
Cohesion: 0.07
Nodes (15): Карта проверок проекта (Checks Map): Polymarket-Sim, Когда направление обязательно, Лестница исправления AAR (Fix Ladder), Матрица проверок риск-менеджмента (tests_risk.py), Направления проверок, Ведомость, Исправления, Разбор 2026-11-03: Стагнация капитала, фиктивная альфа оракула и паралич слотов (+7 more)

### Community 14 - "Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement"
Cohesion: 0.29
Nodes (6): Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement, Gate 1: Unit & Behavior Risk Tests, Gate 2: Full Test Suite, Gate 3: Auto-Governor & Status Inspection, Gate 4: Knowledge Graph Synchronization, Gate 5: Holdout Scenario Isolation (Judge Gate)

### Community 18 - ".monitor_and_manage_shadow_positions"
Cohesion: 0.27
Nodes (4): Ведомость, Исправления, Разбор 2026-11-10: сбой циклов из-за отсутствующего поля MIN_HOURS_TO_CLOSE_EXIT при появлении теневых позиций, Чем доказано, что ловится

### Community 19 - "Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса"
Cohesion: 0.40
Nodes (4): Ведомость, Исправления, Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса, Чем доказано, что ловится

### Community 20 - "EvaluationResult"
Cohesion: 0.16
Nodes (4): EvaluationResult, OrderBookSimulation, TestE2EShadowPortfolio, GrokCharterPaperTrader

### Community 21 - "oracles.py"
Cohesion: 0.23
Nodes (3): fetch_polymarket_json(), fetch_standard_url(), resolve_secure_ip()

### Community 22 - "Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC"
Cohesion: 0.24
Nodes (6): Ведомость, Исправления, Первопричина (Root Cause), Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC, check_and_send_daily_digest(), _plural_deals()

### Community 23 - "polymarket_api.py"
Cohesion: 0.13
Nodes (6): extract_resolution_source(), fetch_active_markets(), fetch_clob_book(), fetch_market_by_id(), parse_market_dict(), simulate_clob_sell_shares()

### Community 24 - "TestShadowTrader"
Cohesion: 0.15
Nodes (4): Task 2: Shadow Market Evaluation & Position Lifecycle in `trader.py`, simulate_clob_buy_and_exit_check(), make_market_info(), TestShadowTrader

### Community 25 - ".test_e2e_dual_track_execution"
Cohesion: 0.33
Nodes (3): make_market(), side_effect_buy(), side_effect_eval()

### Community 30 - "extract_event_key"
Cohesion: 0.13
Nodes (3): classify_market_category(), extract_event_key(), parse_canonical_date_or_range()

## Knowledge Gaps
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `TestRiskManagementV2` connect `TestRiskManagementV2` to `test_holdout_invariants.py`, `SimDatabase`, `MarketInfo`, `AutoGovernor`, `SportsOddsOracle`, `.run_cycle`, `Матрица проверок риск-менеджмента (tests_risk.py)`, `.open_position`, `.get_open_positions`, `tests_risk.py`, `EvaluationResult`, `Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC`, `polymarket_api.py`, `TestRiskManagementV2`, `._fetch_espn_games`, `NewsAndOrderbookOracle`, `extract_event_key`, `.run_cycle`, `._fetch_odds_api_games`?**
  _High betweenness centrality (0.256) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `TestRiskManagementV2` (e.g. with `AutoGovernor` and `SimDatabase`) actually correct?**
  _`TestRiskManagementV2` has 11 INFERRED edges - model-reasoned connections that need verification._
- **Should `TestRiskManagementV2` be split into smaller, more focused modules?**
  _Cohesion score 0.10507246376811594 - nodes in this community are weakly interconnected._
- **Why does `SimDatabase` connect `SimDatabase` to `TestRiskManagementV2`, `MarketInfo`, `AutoGovernor`, `Матрица проверок риск-менеджмента (tests_risk.py)`, `.open_position`, `.get_open_positions`, `tests_risk.py`, `EvaluationResult`, `TestShadowTrader`?**
  _High betweenness centrality (0.183) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `SimDatabase` (e.g. with `AutoGovernor` and `generate_reports()`) actually correct?**
  _`SimDatabase` has 11 INFERRED edges - model-reasoned connections that need verification._
- **Should `SimDatabase` be split into smaller, more focused modules?**
  _Cohesion score 0.05274725274725275 - nodes in this community are weakly interconnected._
- **Why does `GrokCharterPaperTrader` connect `EvaluationResult` to `.run_cycle`, `TestRiskManagementV2`, `SimDatabase`, `MarketInfo`, `AutoGovernor`, `SportsOddsOracle`, `.run_cycle`, `Матрица проверок риск-менеджмента (tests_risk.py)`, `.open_position`, `.get_open_positions`, `tests_risk.py`, `.monitor_and_manage_shadow_positions`, `TestShadowTrader`, `TestRiskManagementV2`, `NewsAndOrderbookOracle`?**
  _High betweenness centrality (0.108) - this node is a cross-community bridge._