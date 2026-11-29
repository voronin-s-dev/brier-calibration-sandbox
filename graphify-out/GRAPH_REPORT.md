# Graph Report - Polymarket-Sim  (2026-11-29)

## Corpus Check
- 36 files · ~199,318 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 4, .db 1, .ini 1)

## Summary
- 516 nodes · 1326 edges · 35 communities (19 shown, 16 thin omitted)
- Extraction: 78% EXTRACTED · 22% INFERRED · 0% AMBIGUOUS · INFERRED: 290 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b36bd21b`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- CryptoOracle
- SimDatabase
- extract_event_key
- .open_shadow_position
- SportsOddsOracle
- AutoGovernor
- 🧠 Реестр авто-доработок и полуавтоматических решений (Auto-Governor)
- 📊 Отчёт симулятора Polymarket (Устав Grok Bot — Демо-счёт)
- README.md
- Polymarket Simulation and Agentic Market Architecture
- MarketInfo
- GrokCharterPaperTrader
- .test_reports_cadence_stale_warning
- Разбор 2026-11-03: Стагнация капитала, фиктивная альфа оракула и паралич слотов
- Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement
- oracles.py
- Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC
- Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса
- .compute_kelly_sizing
- generate_reports
- run_sim.py
- .monitor_and_manage_shadow_positions
- http_tls.py
- TestRiskManagementV2
- trader.py
- NewsAndOrderbookOracle
- is_esports_market
- .test_e2e_dual_track_execution
- .test_multi_category_filter_partitioning

## God Nodes (most connected - your core abstractions)
1. `SimDatabase` - 82 edges
2. `TestRiskManagementV2` - 80 edges
3. `GrokCharterPaperTrader` - 64 edges
4. `MarketInfo` - 63 edges
5. `AutoGovernor` - 30 edges
6. `EvaluationResult` - 23 edges
7. `generate_reports()` - 22 edges
8. `main()` - 22 edges
9. `WeatherOracle` - 20 edges
10. `SportsOddsOracle` - 20 edges

## Surprising Connections (you probably didn't know these)
- `Global Constraints` --references--> `simulate_clob_sell_shares()`  [INFERRED]
  docs/superpowers/plans/2026-10-28-shadow-portfolio.md → polymarket_api.py
- `Ведомость` --references--> `check_and_send_daily_digest()`  [INFERRED]
  .agents/aar/runs/2026-11-11-daily-digest-midnight-early-trigger-aar.md → telegram_notify.py
- `Лестница исправления AAR (Fix Ladder)` --references--> `AutoGovernor`  [INFERRED]
  .agents/aar/checks-map.md → auto_governor.py
- `Task 1: Shadow Portfolio Database Schema & Access Layer` --references--> `SimDatabase`  [INFERRED]
  docs/superpowers/plans/2026-10-28-shadow-portfolio.md → database.py
- `Task 2: Shadow Market Evaluation & Position Lifecycle in `trader.py`` --references--> `simulate_clob_sell_shares()`  [INFERRED]
  docs/superpowers/plans/2026-10-28-shadow-portfolio.md → polymarket_api.py

## Import Cycles
- None detected.

## Communities (35 total, 16 thin omitted)

### Community 0 - "CryptoOracle"
Cohesion: 0.11
Nodes (4): calibrate_probability(), CryptoOracle, norm_cdf(), TestHoldoutInvariants

### Community 3 - ".open_shadow_position"
Cohesion: 0.14
Nodes (4): Task 1: Shadow Portfolio Database Schema & Access Layer, Task 2: Shadow Market Evaluation & Position Lifecycle in `trader.py`, TestShadowGovernor, TestShadowPortfolioDatabase

### Community 5 - "AutoGovernor"
Cohesion: 0.07
Nodes (18): Карта проверок проекта (Checks Map): Polymarket-Sim, Когда направление обязательно, Лестница исправления AAR (Fix Ladder), Направления проверок, Ведомость, Исправления, Первопричина (Root Cause), Разбор 2026-11-10: троекратное дублирование уведомления об одобрении доработки #22 в Telegram (+10 more)

### Community 6 - "🧠 Реестр авто-доработок и полуавтоматических решений (Auto-Governor)"
Cohesion: 0.25
Nodes (7): 🛠️ История применённых авто-фиксов и одобренных правок (27), 🟡 Ожидают твоего решения (Полуавтоматический режим: 1), ⚪ Отклонённые и утратившие актуальность предложения (12), Предложение #34: Разморозка категории Crypto: стабильный плюс в песочнице ($+6.78) (`TIER_2_CALIBRATION`), 🧠 Реестр авто-доработок и полуавтоматических решений (Auto-Governor), 🧪 Результаты теневой песочницы (Shadow Sandbox), ⚙️ Текущие активные параметры риск-менеджмента

### Community 7 - "📊 Отчёт симулятора Polymarket (Устав Grok Bot — Демо-счёт)"
Cohesion: 0.29
Nodes (6): Доходность по замороженным категориям (Песочница), 📂 Открытые позиции (0 / 8), 📊 Отчёт симулятора Polymarket (Устав Grok Bot — Демо-счёт), 🔍 Последние проверенные кандидаты и фильтр стакана CLOB, 💰 Состояние виртуального портфеля, 🧪 Теневая песочница (Shadow Sandbox)

### Community 9 - "Polymarket Simulation and Agentic Market Architecture"
Cohesion: 0.33
Nodes (5): 1. Multi-Agent Role Decomposition, 2. Scraping and Resource Optimization (Obscura Integration), 3. Simulation Verification (Unlazy Integration), 4. Holdout Scenario Isolation (Judge Gate), Polymarket Simulation and Agentic Market Architecture

### Community 10 - "MarketInfo"
Cohesion: 0.16
Nodes (5): HighConvictionFactOracle, MarketInfo, _mk(), _mk(), _mk()

### Community 12 - ".test_reports_cadence_stale_warning"
Cohesion: 0.38
Nodes (4): Ведомость, Исправления, Разбор 2026-11-07: подмена 10-минутного мониторинга уставного бота задержкой бесплатного GitHub Actions, Чем доказано, что ловится

### Community 13 - "Разбор 2026-11-03: Стагнация капитала, фиктивная альфа оракула и паралич слотов"
Cohesion: 0.50
Nodes (3): Ведомость, Разбор 2026-11-03: Стагнация капитала, фиктивная альфа оракула и паралич слотов, Чем доказано, что ловится

### Community 14 - "Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement"
Cohesion: 0.29
Nodes (6): Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement, Gate 1: Unit & Behavior Risk Tests, Gate 2: Full Test Suite, Gate 3: Auto-Governor & Status Inspection, Gate 4: Knowledge Graph Synchronization, Gate 5: Holdout Scenario Isolation (Judge Gate)

### Community 16 - "oracles.py"
Cohesion: 0.13
Nodes (4): extract_resolution_source(), fetch_active_markets(), fetch_market_by_id(), parse_market_dict()

### Community 17 - "Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC"
Cohesion: 0.29
Nodes (4): Ведомость, Исправления, Первопричина (Root Cause), Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC

### Community 19 - "Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса"
Cohesion: 0.40
Nodes (4): Ведомость, Исправления, Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса, Чем доказано, что ловится

### Community 20 - ".compute_kelly_sizing"
Cohesion: 0.13
Nodes (3): Матрица проверок риск-менеджмента (tests_risk.py), Исправления, _mk()

### Community 21 - "generate_reports"
Cohesion: 0.15
Nodes (6): generate_reports(), Review Focus, Task 3: Auto-Governor Tier 2 Shadow Category Unfreeze Rule, Task 4: Reporting & Dashboard Integration, Task 5: End-to-End Simulation & Verification, TestShadowReports

### Community 23 - "run_sim.py"
Cohesion: 0.14
Nodes (7): check_and_send_daily_digest(), _load_env_fallback(), notify_position_closed(), _plural_deals(), send_telegram_alert(), load_token_from_env(), trigger_workflow()

### Community 24 - ".monitor_and_manage_shadow_positions"
Cohesion: 0.11
Nodes (7): Ведомость, Исправления, Разбор 2026-11-10: сбой циклов из-за отсутствующего поля MIN_HOURS_TO_CLOSE_EXIT при появлении теневых позиций, Чем доказано, что ловится, print_console_summary(), make_market_info(), TestShadowTrader

### Community 27 - "trader.py"
Cohesion: 0.27
Nodes (4): fetch_clob_book(), OrderBookSimulation, simulate_clob_buy_and_exit_check(), simulate_clob_sell_shares()

### Community 30 - ".test_e2e_dual_track_execution"
Cohesion: 0.25
Nodes (4): make_market(), TestE2EShadowPortfolio, side_effect_buy(), side_effect_eval()

## Knowledge Gaps
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `TestRiskManagementV2` connect `TestRiskManagementV2` to `CryptoOracle`, `SimDatabase`, `extract_event_key`, `SportsOddsOracle`, `AutoGovernor`, `MarketInfo`, `GrokCharterPaperTrader`, `.open_position`, `oracles.py`, `Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC`, `tests_risk.py`, `.compute_kelly_sizing`, `generate_reports`, `.run_cycle`, `.monitor_and_manage_shadow_positions`, `trader.py`, `NewsAndOrderbookOracle`, `is_esports_market`, `.test_multi_category_filter_partitioning`, `.is_soccer_draw_trap`, `.test_category_classification_hurricanes_vs_weather`, `.test_notify_position_closed_resolved_loss_explanation`?**
  _High betweenness centrality (0.222) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `SimDatabase` (e.g. with `AutoGovernor` and `generate_reports()`) actually correct?**
  _`SimDatabase` has 11 INFERRED edges - model-reasoned connections that need verification._
- **Should `CryptoOracle` be split into smaller, more focused modules?**
  _Cohesion score 0.1067193675889328 - nodes in this community are weakly interconnected._
- **Why does `SimDatabase` connect `SimDatabase` to `.open_shadow_position`, `AutoGovernor`, `GrokCharterPaperTrader`, `.open_position`, `oracles.py`, `tests_risk.py`, `.compute_kelly_sizing`, `generate_reports`, `.run_cycle`, `run_sim.py`, `.monitor_and_manage_shadow_positions`, `TestRiskManagementV2`, `trader.py`, `.test_e2e_dual_track_execution`, `.test_multi_category_filter_partitioning`?**
  _High betweenness centrality (0.192) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `TestRiskManagementV2` (e.g. with `AutoGovernor` and `SimDatabase`) actually correct?**
  _`TestRiskManagementV2` has 11 INFERRED edges - model-reasoned connections that need verification._
- **Should `SimDatabase` be split into smaller, more focused modules?**
  _Cohesion score 0.12100840336134454 - nodes in this community are weakly interconnected._
- **Why does `GrokCharterPaperTrader` connect `GrokCharterPaperTrader` to `CryptoOracle`, `SimDatabase`, `.open_shadow_position`, `SportsOddsOracle`, `AutoGovernor`, `MarketInfo`, `.open_position`, `tests_risk.py`, `.compute_kelly_sizing`, `generate_reports`, `.run_cycle`, `run_sim.py`, `.monitor_and_manage_shadow_positions`, `TestRiskManagementV2`, `trader.py`, `NewsAndOrderbookOracle`, `.test_e2e_dual_track_execution`, `.test_multi_category_filter_partitioning`, `.is_soccer_draw_trap`?**
  _High betweenness centrality (0.117) - this node is a cross-community bridge._