# Graph Report - Polymarket-Sim  (2026-12-07)

## Corpus Check
- 36 files · ~227,691 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 4, .db 1, .ini 1)

## Summary
- 528 nodes · 1345 edges · 37 communities (18 shown, 19 thin omitted)
- Extraction: 78% EXTRACTED · 22% INFERRED · 0% AMBIGUOUS · INFERRED: 292 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `cafa93ba`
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
- .test_shadow_candidate_funnel_not_starved
- Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement
- Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC
- calibrate_probability
- Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса
- Матрица проверок риск-менеджмента (tests_risk.py)
- generate_reports
- 3. Реализация (How)
- trader.py
- .monitor_and_manage_shadow_positions
- Карта проверок проекта (Checks Map): Polymarket-Sim
- TestRiskManagementV2
- NewsAndOrderbookOracle
- TestShadowReports
- .test_e2e_dual_track_execution
- TestRiskManagementV2
- .monitor_and_manage_shadow_positions
- EvaluationResult
- calibrate_probability

## God Nodes (most connected - your core abstractions)
1. `TestRiskManagementV2` - 84 edges
2. `SimDatabase` - 82 edges
3. `MarketInfo` - 64 edges
4. `GrokCharterPaperTrader` - 64 edges
5. `AutoGovernor` - 30 edges
6. `EvaluationResult` - 23 edges
7. `SportsOddsOracle` - 23 edges
8. `generate_reports()` - 22 edges
9. `WeatherOracle` - 22 edges
10. `main()` - 22 edges

## Surprising Connections (you probably didn't know these)
- `Лестница исправления AAR (Fix Ladder)` --references--> `AutoGovernor`  [INFERRED]
  .agents/aar/checks-map.md → auto_governor.py
- `Ведомость` --references--> `check_and_send_daily_digest()`  [INFERRED]
  .agents/aar/runs/2026-11-11-daily-digest-midnight-early-trigger-aar.md → telegram_notify.py
- `Shadow Portfolio (Sandbox) Implementation Plan` --references--> `AutoGovernor`  [INFERRED]
  docs/superpowers/plans/2026-10-28-shadow-portfolio.md → auto_governor.py
- `3. Реализация (How)` --references--> `AutoGovernor`  [INFERRED]
  .specs/archive/2026-10-25_risk_management_v2.md → auto_governor.py
- `Task 1: Shadow Portfolio Database Schema & Access Layer` --references--> `SimDatabase`  [INFERRED]
  docs/superpowers/plans/2026-10-28-shadow-portfolio.md → database.py

## Import Cycles
- None detected.

## Communities (37 total, 19 thin omitted)

### Community 3 - ".open_shadow_position"
Cohesion: 0.14
Nodes (3): Task 1: Shadow Portfolio Database Schema & Access Layer, TestShadowGovernor, TestShadowPortfolioDatabase

### Community 5 - "AutoGovernor"
Cohesion: 0.13
Nodes (7): Ведомость, Исправления, Первопричина (Root Cause), Разбор 2026-11-10: троекратное дублирование уведомления об одобрении доработки #22 в Telegram, AutoGovernor, git_sync_snapshot(), main()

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
Cohesion: 0.13
Nodes (6): HighConvictionFactOracle, is_esports_market(), MarketInfo, _mk(), _mk(), _mk()

### Community 12 - ".test_reports_cadence_stale_warning"
Cohesion: 0.38
Nodes (4): Ведомость, Исправления, Разбор 2026-11-07: подмена 10-минутного мониторинга уставного бота задержкой бесплатного GitHub Actions, Чем доказано, что ловится

### Community 13 - ".test_shadow_candidate_funnel_not_starved"
Cohesion: 0.20
Nodes (5): Ведомость, Исправления, Разбор 2026-11-03: Стагнация капитала, фиктивная альфа оракула и паралич слотов, Чем доказано, что ловится, _mk()

### Community 14 - "Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement"
Cohesion: 0.29
Nodes (6): Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement, Gate 1: Unit & Behavior Risk Tests, Gate 2: Full Test Suite, Gate 3: Auto-Governor & Status Inspection, Gate 4: Knowledge Graph Synchronization, Gate 5: Holdout Scenario Isolation (Judge Gate)

### Community 17 - "Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC"
Cohesion: 0.29
Nodes (4): Ведомость, Исправления, Первопричина (Root Cause), Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC

### Community 19 - "Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса"
Cohesion: 0.40
Nodes (4): Ведомость, Исправления, Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса, Чем доказано, что ловится

### Community 21 - "generate_reports"
Cohesion: 0.17
Nodes (6): generate_reports(), Review Focus, Task 3: Auto-Governor Tier 2 Shadow Category Unfreeze Rule, Task 4: Reporting & Dashboard Integration, Task 5: End-to-End Simulation & Verification, print_console_summary()

### Community 22 - "3. Реализация (How)"
Cohesion: 0.33
Nodes (5): 1. Зачем (Why), 2. Требования (Requirements), 3. Реализация (How), 4. Чеклист верификации, Спецификация: Risk Management & Budget Protection v2

### Community 23 - "trader.py"
Cohesion: 0.06
Nodes (17): fetch_polymarket_json(), fetch_standard_url(), resolve_secure_ip(), classify_market_category(), extract_resolution_source(), fetch_active_markets(), fetch_market_by_id(), OrderBookSimulation (+9 more)

### Community 24 - ".monitor_and_manage_shadow_positions"
Cohesion: 0.14
Nodes (6): Ведомость, Исправления, Разбор 2026-11-10: сбой циклов из-за отсутствующего поля MIN_HOURS_TO_CLOSE_EXIT при появлении теневых позиций, Чем доказано, что ловится, make_market_info(), TestShadowTrader

### Community 25 - "Карта проверок проекта (Checks Map): Polymarket-Sim"
Cohesion: 0.40
Nodes (4): Карта проверок проекта (Checks Map): Polymarket-Sim, Когда направление обязательно, Лестница исправления AAR (Fix Ladder), Направления проверок

### Community 30 - ".test_e2e_dual_track_execution"
Cohesion: 0.25
Nodes (4): make_market(), TestE2EShadowPortfolio, side_effect_buy(), side_effect_eval()

### Community 32 - ".monitor_and_manage_shadow_positions"
Cohesion: 0.18
Nodes (4): Global Constraints, Shadow Portfolio (Sandbox) Implementation Plan, Task 2: Shadow Market Evaluation & Position Lifecycle in `trader.py`, simulate_clob_sell_shares()

## Knowledge Gaps
- **19 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `TestRiskManagementV2` connect `TestRiskManagementV2` to `CryptoOracle`, `SimDatabase`, `extract_event_key`, `SportsOddsOracle`, `AutoGovernor`, `MarketInfo`, `GrokCharterPaperTrader`, `.test_shadow_candidate_funnel_not_starved`, `.open_position`, `.partition_markets`, `Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC`, `Матрица проверок риск-менеджмента (tests_risk.py)`, `trader.py`, `TestRiskManagementV2`, `.run_cycle`, `NewsAndOrderbookOracle`, `.monitor_and_manage_shadow_positions`, `EvaluationResult`, `.is_social_mention_count_trap`, `.is_soccer_draw_trap`, `calibrate_probability`?**
  _High betweenness centrality (0.234) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `TestRiskManagementV2` (e.g. with `AutoGovernor` and `SimDatabase`) actually correct?**
  _`TestRiskManagementV2` has 11 INFERRED edges - model-reasoned connections that need verification._
- **Should `SimDatabase` be split into smaller, more focused modules?**
  _Cohesion score 0.1310344827586207 - nodes in this community are weakly interconnected._
- **Why does `SimDatabase` connect `SimDatabase` to `.monitor_and_manage_shadow_positions`, `EvaluationResult`, `.open_shadow_position`, `AutoGovernor`, `MarketInfo`, `GrokCharterPaperTrader`, `.test_shadow_candidate_funnel_not_starved`, `.open_position`, `generate_reports`, `trader.py`, `.monitor_and_manage_shadow_positions`, `.run_cycle`, `TestShadowReports`, `.test_e2e_dual_track_execution`, `TestRiskManagementV2`?**
  _High betweenness centrality (0.188) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `SimDatabase` (e.g. with `AutoGovernor` and `generate_reports()`) actually correct?**
  _`SimDatabase` has 11 INFERRED edges - model-reasoned connections that need verification._
- **Should `extract_event_key` be split into smaller, more focused modules?**
  _Cohesion score 0.13333333333333333 - nodes in this community are weakly interconnected._
- **Why does `GrokCharterPaperTrader` connect `GrokCharterPaperTrader` to `CryptoOracle`, `SimDatabase`, `SportsOddsOracle`, `AutoGovernor`, `MarketInfo`, `.test_shadow_candidate_funnel_not_starved`, `.open_position`, `.partition_markets`, `Матрица проверок риск-менеджмента (tests_risk.py)`, `generate_reports`, `3. Реализация (How)`, `trader.py`, `.monitor_and_manage_shadow_positions`, `TestRiskManagementV2`, `.run_cycle`, `NewsAndOrderbookOracle`, `.test_e2e_dual_track_execution`, `TestRiskManagementV2`, `.monitor_and_manage_shadow_positions`, `EvaluationResult`, `.is_social_mention_count_trap`, `.is_soccer_draw_trap`?**
  _High betweenness centrality (0.115) - this node is a cross-community bridge._