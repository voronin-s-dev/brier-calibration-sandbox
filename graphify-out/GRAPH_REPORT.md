# Graph Report - Polymarket-Sim  (2026-12-09)

## Corpus Check
- 37 files · ~234,971 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 4, .db 1, .ini 1)

## Summary
- 534 nodes · 1356 edges · 35 communities (19 shown, 16 thin omitted)
- Extraction: 78% EXTRACTED · 22% INFERRED · 0% AMBIGUOUS · INFERRED: 294 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `cc04c7aa`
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
- Матрица проверок риск-менеджмента (tests_risk.py)
- Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement
- Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC
- Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса
- TestRiskManagementV2
- generate_reports
- TestShadowGovernor
- run_sim.py
- .monitor_and_manage_shadow_positions
- http_tls.py
- TestRiskManagementV2
- Разбор 2026-11-03: Стагнация капитала, фиктивная альфа оракула и паралич слотов
- NewsAndOrderbookOracle
- agyfast-rs.md
- .test_e2e_dual_track_execution
- trader.py
- .monitor_and_manage_shadow_positions
- EvaluationResult
- oracles.py

## God Nodes (most connected - your core abstractions)
1. `TestRiskManagementV2` - 86 edges
2. `SimDatabase` - 82 edges
3. `MarketInfo` - 65 edges
4. `GrokCharterPaperTrader` - 64 edges
5. `AutoGovernor` - 30 edges
6. `SportsOddsOracle` - 25 edges
7. `EvaluationResult` - 23 edges
8. `generate_reports()` - 22 edges
9. `WeatherOracle` - 22 edges
10. `main()` - 22 edges

## Surprising Connections (you probably didn't know these)
- `Ведомость` --references--> `check_and_send_daily_digest()`  [INFERRED]
  .agents/aar/runs/2026-11-11-daily-digest-midnight-early-trigger-aar.md → telegram_notify.py
- `Лестница исправления AAR (Fix Ladder)` --references--> `AutoGovernor`  [INFERRED]
  .agents/aar/checks-map.md → auto_governor.py
- `Shadow Portfolio (Sandbox) Implementation Plan` --references--> `AutoGovernor`  [INFERRED]
  docs/superpowers/plans/2026-10-28-shadow-portfolio.md → auto_governor.py
- `3. Реализация (How)` --references--> `AutoGovernor`  [INFERRED]
  .specs/archive/2026-10-25_risk_management_v2.md → auto_governor.py
- `Task 1: Shadow Portfolio Database Schema & Access Layer` --references--> `SimDatabase`  [INFERRED]
  docs/superpowers/plans/2026-10-28-shadow-portfolio.md → database.py

## Import Cycles
- None detected.

## Communities (35 total, 16 thin omitted)

### Community 2 - "extract_event_key"
Cohesion: 0.08
Nodes (8): 1. Зачем (Why), 2. Требования (Requirements), 3. Реализация (How), 4. Чеклист верификации, Спецификация: Risk Management & Budget Protection v2, TestHoldoutInvariants, extract_event_key(), parse_canonical_date_or_range()

### Community 3 - ".open_shadow_position"
Cohesion: 0.16
Nodes (5): Review Focus, Task 1: Shadow Portfolio Database Schema & Access Layer, Task 2: Shadow Market Evaluation & Position Lifecycle in `trader.py`, Task 5: End-to-End Simulation & Verification, TestShadowPortfolioDatabase

### Community 5 - "AutoGovernor"
Cohesion: 0.10
Nodes (12): Карта проверок проекта (Checks Map): Polymarket-Sim, Когда направление обязательно, Лестница исправления AAR (Fix Ladder), Направления проверок, Ведомость, Исправления, Первопричина (Root Cause), Разбор 2026-11-10: троекратное дублирование уведомления об одобрении доработки #22 в Telegram (+4 more)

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
Cohesion: 0.22
Nodes (4): HighConvictionFactOracle, MarketInfo, _mk(), _mk()

### Community 12 - ".test_reports_cadence_stale_warning"
Cohesion: 0.38
Nodes (4): Ведомость, Исправления, Разбор 2026-11-07: подмена 10-минутного мониторинга уставного бота задержкой бесплатного GitHub Actions, Чем доказано, что ловится

### Community 13 - "Матрица проверок риск-менеджмента (tests_risk.py)"
Cohesion: 0.20
Nodes (4): Матрица проверок риск-менеджмента (tests_risk.py), Исправления, _mk(), _mk()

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
Cohesion: 0.19
Nodes (3): generate_reports(), Task 4: Reporting & Dashboard Integration, TestShadowReports

### Community 23 - "run_sim.py"
Cohesion: 0.14
Nodes (7): check_and_send_daily_digest(), _load_env_fallback(), notify_position_closed(), _plural_deals(), send_telegram_alert(), load_token_from_env(), trigger_workflow()

### Community 25 - "http_tls.py"
Cohesion: 0.25
Nodes (3): fetch_polymarket_json(), fetch_standard_url(), resolve_secure_ip()

### Community 27 - "Разбор 2026-11-03: Стагнация капитала, фиктивная альфа оракула и паралич слотов"
Cohesion: 0.50
Nodes (3): Ведомость, Разбор 2026-11-03: Стагнация капитала, фиктивная альфа оракула и паралич слотов, Чем доказано, что ловится

### Community 30 - ".test_e2e_dual_track_execution"
Cohesion: 0.22
Nodes (4): make_market(), TestE2EShadowPortfolio, side_effect_buy(), side_effect_eval()

### Community 31 - "trader.py"
Cohesion: 0.12
Nodes (8): classify_market_category(), extract_resolution_source(), fetch_active_markets(), fetch_clob_book(), fetch_market_by_id(), OrderBookSimulation, parse_market_dict(), simulate_clob_buy_and_exit_check()

### Community 32 - ".monitor_and_manage_shadow_positions"
Cohesion: 0.18
Nodes (7): Ведомость, Исправления, Разбор 2026-11-10: сбой циклов из-за отсутствующего поля MIN_HOURS_TO_CLOSE_EXIT при появлении теневых позиций, Чем доказано, что ловится, Global Constraints, Shadow Portfolio (Sandbox) Implementation Plan, simulate_clob_sell_shares()

## Knowledge Gaps
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `TestRiskManagementV2` connect `TestRiskManagementV2` to `CryptoOracle`, `SimDatabase`, `extract_event_key`, `SportsOddsOracle`, `AutoGovernor`, `MarketInfo`, `GrokCharterPaperTrader`, `Матрица проверок риск-менеджмента (tests_risk.py)`, `.open_position`, `.partition_markets`, `Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC`, `tests_risk.py`, `generate_reports`, `TestShadowGovernor`, `run_sim.py`, `.monitor_and_manage_shadow_positions`, `TestRiskManagementV2`, `NewsAndOrderbookOracle`, `trader.py`, `EvaluationResult`, `oracles.py`?**
  _High betweenness centrality (0.237) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `TestRiskManagementV2` (e.g. with `AutoGovernor` and `SimDatabase`) actually correct?**
  _`TestRiskManagementV2` has 11 INFERRED edges - model-reasoned connections that need verification._
- **Should `SimDatabase` be split into smaller, more focused modules?**
  _Cohesion score 0.1425287356321839 - nodes in this community are weakly interconnected._
- **Why does `SimDatabase` connect `SimDatabase` to `EvaluationResult`, `.open_shadow_position`, `AutoGovernor`, `GrokCharterPaperTrader`, `Матрица проверок риск-менеджмента (tests_risk.py)`, `.open_position`, `.partition_markets`, `tests_risk.py`, `TestRiskManagementV2`, `generate_reports`, `TestShadowGovernor`, `run_sim.py`, `.monitor_and_manage_shadow_positions`, `.test_e2e_dual_track_execution`, `trader.py`?**
  _High betweenness centrality (0.185) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `SimDatabase` (e.g. with `AutoGovernor` and `generate_reports()`) actually correct?**
  _`SimDatabase` has 11 INFERRED edges - model-reasoned connections that need verification._
- **Should `extract_event_key` be split into smaller, more focused modules?**
  _Cohesion score 0.08333333333333333 - nodes in this community are weakly interconnected._
- **Why does `GrokCharterPaperTrader` connect `GrokCharterPaperTrader` to `CryptoOracle`, `SimDatabase`, `extract_event_key`, `.open_shadow_position`, `SportsOddsOracle`, `AutoGovernor`, `MarketInfo`, `Матрица проверок риск-менеджмента (tests_risk.py)`, `.open_position`, `.partition_markets`, `tests_risk.py`, `TestRiskManagementV2`, `generate_reports`, `run_sim.py`, `.monitor_and_manage_shadow_positions`, `TestRiskManagementV2`, `NewsAndOrderbookOracle`, `.test_e2e_dual_track_execution`, `trader.py`, `.monitor_and_manage_shadow_positions`, `EvaluationResult`?**
  _High betweenness centrality (0.113) - this node is a cross-community bridge._