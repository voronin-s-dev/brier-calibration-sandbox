# Graph Report - Polymarket-Sim  (2026-12-12)

## Corpus Check
- 37 files · ~247,057 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 4, .db 1, .ini 1)

## Summary
- 553 nodes · 1413 edges · 38 communities (19 shown, 19 thin omitted)
- Extraction: 78% EXTRACTED · 22% INFERRED · 0% AMBIGUOUS · INFERRED: 312 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `906d2f54`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- MarketInfo
- TestRiskManagementV2
- .open_shadow_position
- MarketInfo
- AutoGovernor
- 🧠 Реестр авто-доработок и полуавтоматических решений (Auto-Governor)
- 📊 Отчёт симулятора Polymarket (Устав Grok Bot — Демо-счёт)
- README.md
- Polymarket Simulation and Agentic Market Architecture
- SportsOddsOracle
- telegram_notify.py
- Матрица проверок риск-менеджмента (tests_risk.py)
- Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement
- .open_position
- GrokCharterPaperTrader
- .monitor_and_manage_shadow_positions
- Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса
- EvaluationResult
- oracles.py
- Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC
- polymarket_api.py
- TestShadowTrader
- generate_reports
- TestRiskManagementV2
- ._fetch_espn_games
- NewsAndOrderbookOracle
- agyfast-rs.md
- trader.py
- .monitor_and_manage_shadow_positions
- .test_reports_cadence_stale_warning
- TestShadowReports

## God Nodes (most connected - your core abstractions)
1. `TestRiskManagementV2` - 95 edges
2. `SimDatabase` - 84 edges
3. `MarketInfo` - 71 edges
4. `GrokCharterPaperTrader` - 66 edges
5. `AutoGovernor` - 30 edges
6. `SportsOddsOracle` - 30 edges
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

## Communities (38 total, 19 thin omitted)

### Community 3 - ".open_shadow_position"
Cohesion: 0.13
Nodes (3): Task 1: Shadow Portfolio Database Schema & Access Layer, TestShadowGovernor, TestShadowPortfolioDatabase

### Community 4 - "MarketInfo"
Cohesion: 0.17
Nodes (6): HighConvictionFactOracle, is_esports_market(), MarketInfo, _mk(), _mk(), _mk()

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

### Community 12 - "telegram_notify.py"
Cohesion: 0.17
Nodes (7): check_and_send_daily_digest(), _load_env_fallback(), notify_position_closed(), _plural_deals(), send_telegram_alert(), load_token_from_env(), trigger_workflow()

### Community 13 - "Матрица проверок риск-менеджмента (tests_risk.py)"
Cohesion: 0.05
Nodes (17): Карта проверок проекта (Checks Map): Polymarket-Sim, Когда направление обязательно, Лестница исправления AAR (Fix Ladder), Матрица проверок риск-менеджмента (tests_risk.py), Направления проверок, Ведомость, Исправления, Разбор 2026-11-03: Стагнация капитала, фиктивная альфа оракула и паралич слотов (+9 more)

### Community 14 - "Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement"
Cohesion: 0.29
Nodes (6): Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement, Gate 1: Unit & Behavior Risk Tests, Gate 2: Full Test Suite, Gate 3: Auto-Governor & Status Inspection, Gate 4: Knowledge Graph Synchronization, Gate 5: Holdout Scenario Isolation (Judge Gate)

### Community 18 - ".monitor_and_manage_shadow_positions"
Cohesion: 0.38
Nodes (4): Ведомость, Исправления, Разбор 2026-11-10: сбой циклов из-за отсутствующего поля MIN_HOURS_TO_CLOSE_EXIT при появлении теневых позиций, Чем доказано, что ловится

### Community 19 - "Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса"
Cohesion: 0.40
Nodes (4): Ведомость, Исправления, Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса, Чем доказано, что ловится

### Community 20 - "EvaluationResult"
Cohesion: 0.15
Nodes (6): EvaluationResult, OrderBookSimulation, make_market(), TestE2EShadowPortfolio, side_effect_buy(), side_effect_eval()

### Community 21 - "oracles.py"
Cohesion: 0.17
Nodes (3): fetch_polymarket_json(), fetch_standard_url(), resolve_secure_ip()

### Community 22 - "Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC"
Cohesion: 0.29
Nodes (4): Ведомость, Исправления, Первопричина (Root Cause), Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC

### Community 23 - "polymarket_api.py"
Cohesion: 0.13
Nodes (5): classify_market_category(), extract_resolution_source(), fetch_active_markets(), fetch_market_by_id(), parse_market_dict()

### Community 25 - "generate_reports"
Cohesion: 0.20
Nodes (6): generate_reports(), Review Focus, Task 3: Auto-Governor Tier 2 Shadow Category Unfreeze Rule, Task 4: Reporting & Dashboard Integration, Task 5: End-to-End Simulation & Verification, print_console_summary()

### Community 30 - "trader.py"
Cohesion: 0.20
Nodes (4): fetch_clob_book(), simulate_clob_buy_and_exit_check(), extract_event_key(), parse_canonical_date_or_range()

### Community 31 - ".monitor_and_manage_shadow_positions"
Cohesion: 0.18
Nodes (4): Global Constraints, Shadow Portfolio (Sandbox) Implementation Plan, Task 2: Shadow Market Evaluation & Position Lifecycle in `trader.py`, simulate_clob_sell_shares()

### Community 34 - ".test_reports_cadence_stale_warning"
Cohesion: 0.38
Nodes (4): Ведомость, Исправления, Разбор 2026-11-07: подмена 10-минутного мониторинга уставного бота задержкой бесплатного GitHub Actions, Чем доказано, что ловится

## Knowledge Gaps
- **19 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `TestRiskManagementV2` connect `TestRiskManagementV2` to `MarketInfo`, `._connect`, `MarketInfo`, `AutoGovernor`, `SportsOddsOracle`, `.run_cycle`, `Матрица проверок риск-менеджмента (tests_risk.py)`, `.open_position`, `GrokCharterPaperTrader`, `tests_risk.py`, `EvaluationResult`, `Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC`, `polymarket_api.py`, `TestRiskManagementV2`, `._fetch_espn_games`, `NewsAndOrderbookOracle`, `.monitor_and_manage_shadow_positions`, `.run_cycle`, `._fetch_odds_api_games`, `.evaluate`, `.test_recently_closed_market_cooldown_prevents_churn`?**
  _High betweenness centrality (0.257) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `TestRiskManagementV2` (e.g. with `AutoGovernor` and `SimDatabase`) actually correct?**
  _`TestRiskManagementV2` has 11 INFERRED edges - model-reasoned connections that need verification._
- **Should `._connect` be split into smaller, more focused modules?**
  _Cohesion score 0.13043478260869565 - nodes in this community are weakly interconnected._
- **Why does `SimDatabase` connect `.open_position` to `.run_cycle`, `._connect`, `TestRiskManagementV2`, `.open_shadow_position`, `.test_recently_closed_market_cooldown_prevents_churn`, `AutoGovernor`, `TestShadowReports`, `Матрица проверок риск-менеджмента (tests_risk.py)`, `GrokCharterPaperTrader`, `tests_risk.py`, `EvaluationResult`, `TestShadowTrader`, `generate_reports`, `trader.py`, `.monitor_and_manage_shadow_positions`?**
  _High betweenness centrality (0.181) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `SimDatabase` (e.g. with `AutoGovernor` and `generate_reports()`) actually correct?**
  _`SimDatabase` has 11 INFERRED edges - model-reasoned connections that need verification._
- **Should `TestRiskManagementV2` be split into smaller, more focused modules?**
  _Cohesion score 0.07692307692307693 - nodes in this community are weakly interconnected._
- **Why does `GrokCharterPaperTrader` connect `GrokCharterPaperTrader` to `MarketInfo`, `._connect`, `TestRiskManagementV2`, `MarketInfo`, `AutoGovernor`, `SportsOddsOracle`, `.run_cycle`, `Матрица проверок риск-менеджмента (tests_risk.py)`, `.open_position`, `tests_risk.py`, `.monitor_and_manage_shadow_positions`, `EvaluationResult`, `TestShadowTrader`, `generate_reports`, `TestRiskManagementV2`, `NewsAndOrderbookOracle`, `trader.py`, `.monitor_and_manage_shadow_positions`, `.run_cycle`?**
  _High betweenness centrality (0.109) - this node is a cross-community bridge._