# Graph Report - Polymarket-Sim  (2026-12-09)

## Corpus Check
- 37 files · ~235,184 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 4, .db 1, .ini 1)

## Summary
- 538 nodes · 1366 edges · 33 communities (17 shown, 16 thin omitted)
- Extraction: 78% EXTRACTED · 22% INFERRED · 0% AMBIGUOUS · INFERRED: 296 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `639b3df8`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- CryptoOracle
- SimDatabase
- Матрица проверок риск-менеджмента (tests_risk.py)
- .open_shadow_position
- SportsOddsOracle
- AutoGovernor
- 🧠 Реестр авто-доработок и полуавтоматических решений (Auto-Governor)
- 📊 Отчёт симулятора Polymarket (Устав Grok Bot — Демо-счёт)
- README.md
- Polymarket Simulation and Agentic Market Architecture
- MarketInfo
- .test_reports_cadence_stale_warning
- Матрица проверок риск-менеджмента (tests_risk.py)
- Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement
- GrokCharterPaperTrader
- Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC
- trader.py
- Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса
- TestRiskManagementV2
- generate_reports
- .test_multi_category_filter_partitioning
- .monitor_and_manage_shadow_positions
- TestRiskManagementV2
- NewsAndOrderbookOracle
- agyfast-rs.md
- .test_e2e_dual_track_execution
- .get_open_positions
- .monitor_and_manage_shadow_positions
- MarketInfo

## God Nodes (most connected - your core abstractions)
1. `TestRiskManagementV2` - 88 edges
2. `SimDatabase` - 82 edges
3. `MarketInfo` - 66 edges
4. `GrokCharterPaperTrader` - 64 edges
5. `AutoGovernor` - 30 edges
6. `SportsOddsOracle` - 26 edges
7. `EvaluationResult` - 23 edges
8. `generate_reports()` - 22 edges
9. `WeatherOracle` - 22 edges
10. `main()` - 22 edges

## Surprising Connections (you probably didn't know these)
- `Global Constraints` --references--> `simulate_clob_sell_shares()`  [INFERRED]
  docs/superpowers/plans/2026-10-28-shadow-portfolio.md → polymarket_api.py
- `Лестница исправления AAR (Fix Ladder)` --references--> `AutoGovernor`  [INFERRED]
  .agents/aar/checks-map.md → auto_governor.py
- `Shadow Portfolio (Sandbox) Implementation Plan` --references--> `AutoGovernor`  [INFERRED]
  docs/superpowers/plans/2026-10-28-shadow-portfolio.md → auto_governor.py
- `Task 1: Shadow Portfolio Database Schema & Access Layer` --references--> `SimDatabase`  [INFERRED]
  docs/superpowers/plans/2026-10-28-shadow-portfolio.md → database.py
- `Исправления` --references--> `main()`  [INFERRED]
  .agents/aar/runs/2026-11-10-shadow-missing-attribute-time-exit-aar.md → run_sim.py

## Import Cycles
- None detected.

## Communities (33 total, 16 thin omitted)

### Community 0 - "CryptoOracle"
Cohesion: 0.11
Nodes (4): calibrate_probability(), CryptoOracle, norm_cdf(), TestHoldoutInvariants

### Community 3 - ".open_shadow_position"
Cohesion: 0.13
Nodes (3): Task 1: Shadow Portfolio Database Schema & Access Layer, TestShadowGovernor, TestShadowPortfolioDatabase

### Community 5 - "AutoGovernor"
Cohesion: 0.07
Nodes (19): Карта проверок проекта (Checks Map): Polymarket-Sim, Когда направление обязательно, Лестница исправления AAR (Fix Ladder), Направления проверок, Ведомость, Исправления, Первопричина (Root Cause), Разбор 2026-11-10: троекратное дублирование уведомления об одобрении доработки #22 в Telegram (+11 more)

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
Nodes (4): HighConvictionFactOracle, is_esports_market(), _mk(), _mk()

### Community 12 - ".test_reports_cadence_stale_warning"
Cohesion: 0.38
Nodes (4): Ведомость, Исправления, Разбор 2026-11-07: подмена 10-минутного мониторинга уставного бота задержкой бесплатного GitHub Actions, Чем доказано, что ловится

### Community 13 - "Матрица проверок риск-менеджмента (tests_risk.py)"
Cohesion: 0.15
Nodes (6): Ведомость, Исправления, Разбор 2026-11-03: Стагнация капитала, фиктивная альфа оракула и паралич слотов, Чем доказано, что ловится, _mk(), _mk()

### Community 14 - "Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement"
Cohesion: 0.29
Nodes (6): Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement, Gate 1: Unit & Behavior Risk Tests, Gate 2: Full Test Suite, Gate 3: Auto-Governor & Status Inspection, Gate 4: Knowledge Graph Synchronization, Gate 5: Holdout Scenario Isolation (Judge Gate)

### Community 17 - "Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC"
Cohesion: 0.24
Nodes (6): Ведомость, Исправления, Первопричина (Root Cause), Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC, check_and_send_daily_digest(), _plural_deals()

### Community 18 - "trader.py"
Cohesion: 0.06
Nodes (15): fetch_polymarket_json(), fetch_standard_url(), resolve_secure_ip(), classify_market_category(), extract_resolution_source(), fetch_active_markets(), fetch_clob_book(), OrderBookSimulation (+7 more)

### Community 19 - "Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса"
Cohesion: 0.40
Nodes (4): Ведомость, Исправления, Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса, Чем доказано, что ловится

### Community 21 - "generate_reports"
Cohesion: 0.24
Nodes (3): generate_reports(), Task 4: Reporting & Dashboard Integration, print_console_summary()

### Community 24 - ".monitor_and_manage_shadow_positions"
Cohesion: 0.14
Nodes (6): Ведомость, Исправления, Разбор 2026-11-10: сбой циклов из-за отсутствующего поля MIN_HOURS_TO_CLOSE_EXIT при появлении теневых позиций, Чем доказано, что ловится, make_market_info(), TestShadowTrader

### Community 30 - ".test_e2e_dual_track_execution"
Cohesion: 0.15
Nodes (5): make_market(), TestE2EShadowPortfolio, side_effect_buy(), side_effect_eval(), TestShadowReports

### Community 31 - ".get_open_positions"
Cohesion: 0.12
Nodes (5): Global Constraints, Review Focus, Shadow Portfolio (Sandbox) Implementation Plan, Task 5: End-to-End Simulation & Verification, fetch_market_by_id()

## Knowledge Gaps
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `TestRiskManagementV2` connect `TestRiskManagementV2` to `CryptoOracle`, `SimDatabase`, `Матрица проверок риск-менеджмента (tests_risk.py)`, `SportsOddsOracle`, `AutoGovernor`, `MarketInfo`, `.run_cycle`, `Матрица проверок риск-менеджмента (tests_risk.py)`, `.open_position`, `GrokCharterPaperTrader`, `Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC`, `trader.py`, `.test_brier_calibration_auto_dismissed_when_score_heals`, `.test_multi_category_filter_partitioning`, `TestRiskManagementV2`, `NewsAndOrderbookOracle`, `.get_open_positions`, `.monitor_and_manage_shadow_positions`, `MarketInfo`, `.test_category_classification_laliga_exact_score_and_geopolitics`?**
  _High betweenness centrality (0.244) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `TestRiskManagementV2` (e.g. with `AutoGovernor` and `SimDatabase`) actually correct?**
  _`TestRiskManagementV2` has 11 INFERRED edges - model-reasoned connections that need verification._
- **Should `CryptoOracle` be split into smaller, more focused modules?**
  _Cohesion score 0.1067193675889328 - nodes in this community are weakly interconnected._
- **Why does `SimDatabase` connect `SimDatabase` to `.monitor_and_manage_shadow_positions`, `MarketInfo`, `.open_shadow_position`, `AutoGovernor`, `.run_cycle`, `Матрица проверок риск-менеджмента (tests_risk.py)`, `.open_position`, `GrokCharterPaperTrader`, `trader.py`, `TestRiskManagementV2`, `generate_reports`, `.test_brier_calibration_auto_dismissed_when_score_heals`, `.test_multi_category_filter_partitioning`, `.monitor_and_manage_shadow_positions`, `.test_e2e_dual_track_execution`, `.get_open_positions`?**
  _High betweenness centrality (0.184) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `SimDatabase` (e.g. with `AutoGovernor` and `generate_reports()`) actually correct?**
  _`SimDatabase` has 11 INFERRED edges - model-reasoned connections that need verification._
- **Should `.open_shadow_position` be split into smaller, more focused modules?**
  _Cohesion score 0.1282051282051282 - nodes in this community are weakly interconnected._
- **Why does `GrokCharterPaperTrader` connect `GrokCharterPaperTrader` to `CryptoOracle`, `SimDatabase`, `Матрица проверок риск-менеджмента (tests_risk.py)`, `SportsOddsOracle`, `AutoGovernor`, `MarketInfo`, `.run_cycle`, `Матрица проверок риск-менеджмента (tests_risk.py)`, `.open_position`, `trader.py`, `TestRiskManagementV2`, `generate_reports`, `.test_multi_category_filter_partitioning`, `.monitor_and_manage_shadow_positions`, `TestRiskManagementV2`, `NewsAndOrderbookOracle`, `.test_e2e_dual_track_execution`, `.get_open_positions`, `.monitor_and_manage_shadow_positions`, `MarketInfo`?**
  _High betweenness centrality (0.112) - this node is a cross-community bridge._