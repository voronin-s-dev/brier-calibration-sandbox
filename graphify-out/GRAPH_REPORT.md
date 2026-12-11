# Graph Report - Polymarket-Sim  (2026-12-11)

## Corpus Check
- 37 files · ~242,732 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 4, .db 1, .ini 1)

## Summary
- 545 nodes · 1389 edges · 32 communities (16 shown, 16 thin omitted)
- Extraction: 78% EXTRACTED · 22% INFERRED · 0% AMBIGUOUS · INFERRED: 304 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `4edf31b8`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- MarketInfo
- TestRiskManagementV2
- .open_shadow_position
- SportsOddsOracle
- AutoGovernor
- 🧠 Реестр авто-доработок и полуавтоматических решений (Auto-Governor)
- 📊 Отчёт симулятора Polymarket (Устав Grok Bot — Демо-счёт)
- README.md
- Polymarket Simulation and Agentic Market Architecture
- MarketInfo
- generate_reports
- Матрица проверок риск-менеджмента (tests_risk.py)
- Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement
- SimDatabase
- GrokCharterPaperTrader
- trader.py
- .monitor_and_manage_shadow_positions
- Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса
- EvaluationResult
- .test_reports_cadence_stale_warning
- Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC
- TestShadowTrader
- Task 2: Shadow Market Evaluation & Position Lifecycle in `trader.py`
- TestRiskManagementV2
- NewsAndOrderbookOracle
- agyfast-rs.md
- simulate_clob_buy_and_exit_check

## God Nodes (most connected - your core abstractions)
1. `TestRiskManagementV2` - 91 edges
2. `SimDatabase` - 82 edges
3. `MarketInfo` - 69 edges
4. `GrokCharterPaperTrader` - 64 edges
5. `AutoGovernor` - 30 edges
6. `SportsOddsOracle` - 29 edges
7. `EvaluationResult` - 23 edges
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

## Communities (32 total, 16 thin omitted)

### Community 3 - ".open_shadow_position"
Cohesion: 0.12
Nodes (3): Task 1: Shadow Portfolio Database Schema & Access Layer, TestShadowGovernor, TestShadowPortfolioDatabase

### Community 5 - "AutoGovernor"
Cohesion: 0.09
Nodes (10): Ведомость, Исправления, Первопричина (Root Cause), Разбор 2026-11-10: троекратное дублирование уведомления об одобрении доработки #22 в Telegram, AutoGovernor, git_sync_snapshot(), main(), _load_env_fallback() (+2 more)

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
Cohesion: 0.15
Nodes (6): HighConvictionFactOracle, is_esports_market(), MarketInfo, _mk(), _mk(), _mk()

### Community 12 - "generate_reports"
Cohesion: 0.15
Nodes (7): generate_reports(), Review Focus, Task 3: Auto-Governor Tier 2 Shadow Category Unfreeze Rule, Task 4: Reporting & Dashboard Integration, Task 5: End-to-End Simulation & Verification, print_console_summary(), TestShadowReports

### Community 13 - "Матрица проверок риск-менеджмента (tests_risk.py)"
Cohesion: 0.07
Nodes (15): Карта проверок проекта (Checks Map): Polymarket-Sim, Когда направление обязательно, Лестница исправления AAR (Fix Ladder), Матрица проверок риск-менеджмента (tests_risk.py), Направления проверок, Ведомость, Исправления, Разбор 2026-11-03: Стагнация капитала, фиктивная альфа оракула и паралич слотов (+7 more)

### Community 14 - "Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement"
Cohesion: 0.29
Nodes (6): Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement, Gate 1: Unit & Behavior Risk Tests, Gate 2: Full Test Suite, Gate 3: Auto-Governor & Status Inspection, Gate 4: Knowledge Graph Synchronization, Gate 5: Holdout Scenario Isolation (Judge Gate)

### Community 17 - "trader.py"
Cohesion: 0.05
Nodes (15): fetch_polymarket_json(), fetch_standard_url(), resolve_secure_ip(), calibrate_probability(), classify_market_category(), extract_resolution_source(), fetch_active_markets(), parse_market_dict() (+7 more)

### Community 18 - ".monitor_and_manage_shadow_positions"
Cohesion: 0.19
Nodes (5): Ведомость, Исправления, Разбор 2026-11-10: сбой циклов из-за отсутствующего поля MIN_HOURS_TO_CLOSE_EXIT при появлении теневых позиций, Чем доказано, что ловится, fetch_market_by_id()

### Community 19 - "Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса"
Cohesion: 0.40
Nodes (4): Ведомость, Исправления, Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса, Чем доказано, что ловится

### Community 20 - "EvaluationResult"
Cohesion: 0.15
Nodes (6): EvaluationResult, OrderBookSimulation, make_market(), TestE2EShadowPortfolio, side_effect_buy(), side_effect_eval()

### Community 21 - ".test_reports_cadence_stale_warning"
Cohesion: 0.38
Nodes (4): Ведомость, Исправления, Разбор 2026-11-07: подмена 10-минутного мониторинга уставного бота задержкой бесплатного GitHub Actions, Чем доказано, что ловится

### Community 22 - "Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC"
Cohesion: 0.29
Nodes (4): Ведомость, Исправления, Первопричина (Root Cause), Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC

### Community 25 - "Task 2: Shadow Market Evaluation & Position Lifecycle in `trader.py`"
Cohesion: 0.33
Nodes (4): Global Constraints, Shadow Portfolio (Sandbox) Implementation Plan, Task 2: Shadow Market Evaluation & Position Lifecycle in `trader.py`, simulate_clob_sell_shares()

## Knowledge Gaps
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `TestRiskManagementV2` connect `TestRiskManagementV2` to `MarketInfo`, `._connect`, `SportsOddsOracle`, `AutoGovernor`, `MarketInfo`, `.run_cycle`, `generate_reports`, `Матрица проверок риск-менеджмента (tests_risk.py)`, `SimDatabase`, `GrokCharterPaperTrader`, `trader.py`, `.monitor_and_manage_shadow_positions`, `EvaluationResult`, `Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC`, `.test_sports_odds_oracle_hungarian_tc_and_saudi_club_matching`, `TestRiskManagementV2`, `.test_recently_closed_market_cooldown_prevents_churn`, `NewsAndOrderbookOracle`, `.run_cycle`?**
  _High betweenness centrality (0.250) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `TestRiskManagementV2` (e.g. with `AutoGovernor` and `SimDatabase`) actually correct?**
  _`TestRiskManagementV2` has 11 INFERRED edges - model-reasoned connections that need verification._
- **Should `._connect` be split into smaller, more focused modules?**
  _Cohesion score 0.14624505928853754 - nodes in this community are weakly interconnected._
- **Why does `SimDatabase` connect `SimDatabase` to `._connect`, `TestRiskManagementV2`, `.open_shadow_position`, `AutoGovernor`, `generate_reports`, `Матрица проверок риск-менеджмента (tests_risk.py)`, `GrokCharterPaperTrader`, `trader.py`, `.monitor_and_manage_shadow_positions`, `EvaluationResult`, `TestShadowTrader`, `.test_recently_closed_market_cooldown_prevents_churn`, `.run_cycle`?**
  _High betweenness centrality (0.182) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `SimDatabase` (e.g. with `AutoGovernor` and `generate_reports()`) actually correct?**
  _`SimDatabase` has 11 INFERRED edges - model-reasoned connections that need verification._
- **Should `TestRiskManagementV2` be split into smaller, more focused modules?**
  _Cohesion score 0.09090909090909091 - nodes in this community are weakly interconnected._
- **Why does `GrokCharterPaperTrader` connect `GrokCharterPaperTrader` to `MarketInfo`, `._connect`, `TestRiskManagementV2`, `SportsOddsOracle`, `AutoGovernor`, `MarketInfo`, `.run_cycle`, `generate_reports`, `Матрица проверок риск-менеджмента (tests_risk.py)`, `SimDatabase`, `trader.py`, `.monitor_and_manage_shadow_positions`, `EvaluationResult`, `TestShadowTrader`, `Task 2: Shadow Market Evaluation & Position Lifecycle in `trader.py``, `TestRiskManagementV2`, `NewsAndOrderbookOracle`, `.run_cycle`?**
  _High betweenness centrality (0.109) - this node is a cross-community bridge._