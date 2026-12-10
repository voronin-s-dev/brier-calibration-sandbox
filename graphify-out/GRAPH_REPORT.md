# Graph Report - Polymarket-Sim  (2026-12-10)

## Corpus Check
- 37 files · ~239,072 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 4, .db 1, .ini 1)

## Summary
- 543 nodes · 1382 edges · 32 communities (18 shown, 14 thin omitted)
- Extraction: 78% EXTRACTED · 22% INFERRED · 0% AMBIGUOUS · INFERRED: 302 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3af16478`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- MarketInfo
- http_tls.py
- extract_event_key
- SimDatabase
- SportsOddsOracle
- AutoGovernor
- 🧠 Реестр авто-доработок и полуавтоматических решений (Auto-Governor)
- 📊 Отчёт симулятора Polymarket (Устав Grok Bot — Демо-счёт)
- README.md
- Polymarket Simulation and Agentic Market Architecture
- MarketInfo
- oracles.py
- .test_shadow_candidate_funnel_not_starved
- Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement
- GrokCharterPaperTrader
- ._evaluate_market_probability
- telegram_notify.py
- polymarket_api.py
- Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса
- Матрица проверок риск-менеджмента (tests_risk.py)
- .test_reports_cadence_stale_warning
- Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC
- .test_multi_category_filter_partitioning
- calibrate_probability
- 3. Реализация (How)
- TestRiskManagementV2
- Карта проверок проекта (Checks Map): Polymarket-Sim
- NewsAndOrderbookOracle
- agyfast-rs.md
- trader.py

## God Nodes (most connected - your core abstractions)
1. `TestRiskManagementV2` - 90 edges
2. `SimDatabase` - 82 edges
3. `MarketInfo` - 68 edges
4. `GrokCharterPaperTrader` - 64 edges
5. `AutoGovernor` - 30 edges
6. `SportsOddsOracle` - 28 edges
7. `EvaluationResult` - 23 edges
8. `generate_reports()` - 22 edges
9. `WeatherOracle` - 22 edges
10. `main()` - 22 edges

## Surprising Connections (you probably didn't know these)
- `Лестница исправления AAR (Fix Ladder)` --references--> `AutoGovernor`  [INFERRED]
  .agents/aar/checks-map.md → auto_governor.py
- `Global Constraints` --references--> `simulate_clob_sell_shares()`  [INFERRED]
  docs/superpowers/plans/2026-10-28-shadow-portfolio.md → polymarket_api.py
- `Ведомость` --references--> `check_and_send_daily_digest()`  [INFERRED]
  .agents/aar/runs/2026-11-11-daily-digest-midnight-early-trigger-aar.md → telegram_notify.py
- `3. Реализация (How)` --references--> `AutoGovernor`  [INFERRED]
  .specs/archive/2026-10-25_risk_management_v2.md → auto_governor.py
- `Task 2: Shadow Market Evaluation & Position Lifecycle in `trader.py`` --references--> `simulate_clob_sell_shares()`  [INFERRED]
  docs/superpowers/plans/2026-10-28-shadow-portfolio.md → polymarket_api.py

## Import Cycles
- None detected.

## Communities (32 total, 14 thin omitted)

### Community 0 - "MarketInfo"
Cohesion: 0.16
Nodes (5): CryptoOracle, MarketInfo, _mk(), _mk(), _mk()

### Community 1 - "http_tls.py"
Cohesion: 0.25
Nodes (3): fetch_polymarket_json(), fetch_standard_url(), resolve_secure_ip()

### Community 3 - "SimDatabase"
Cohesion: 0.05
Nodes (16): Ведомость, Исправления, Разбор 2026-11-10: сбой циклов из-за отсутствующего поля MIN_HOURS_TO_CLOSE_EXIT при появлении теневых позиций, Чем доказано, что ловится, generate_reports(), SimDatabase, Review Focus, Task 1: Shadow Portfolio Database Schema & Access Layer (+8 more)

### Community 5 - "AutoGovernor"
Cohesion: 0.08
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

### Community 13 - ".test_shadow_candidate_funnel_not_starved"
Cohesion: 0.20
Nodes (5): Ведомость, Исправления, Разбор 2026-11-03: Стагнация капитала, фиктивная альфа оракула и паралич слотов, Чем доказано, что ловится, _mk()

### Community 14 - "Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement"
Cohesion: 0.29
Nodes (6): Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement, Gate 1: Unit & Behavior Risk Tests, Gate 2: Full Test Suite, Gate 3: Auto-Governor & Status Inspection, Gate 4: Knowledge Graph Synchronization, Gate 5: Holdout Scenario Isolation (Judge Gate)

### Community 15 - "GrokCharterPaperTrader"
Cohesion: 0.05
Nodes (9): EvaluationResult, OrderBookSimulation, make_market(), TestE2EShadowPortfolio, side_effect_buy(), side_effect_eval(), make_market_info(), TestShadowTrader (+1 more)

### Community 17 - "telegram_notify.py"
Cohesion: 0.20
Nodes (4): check_and_send_daily_digest(), _plural_deals(), load_token_from_env(), trigger_workflow()

### Community 18 - "polymarket_api.py"
Cohesion: 0.15
Nodes (5): classify_market_category(), extract_resolution_source(), fetch_active_markets(), fetch_market_by_id(), parse_market_dict()

### Community 19 - "Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса"
Cohesion: 0.40
Nodes (4): Ведомость, Исправления, Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса, Чем доказано, что ловится

### Community 21 - ".test_reports_cadence_stale_warning"
Cohesion: 0.38
Nodes (4): Ведомость, Исправления, Разбор 2026-11-07: подмена 10-минутного мониторинга уставного бота задержкой бесплатного GitHub Actions, Чем доказано, что ловится

### Community 22 - "Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC"
Cohesion: 0.29
Nodes (4): Ведомость, Исправления, Первопричина (Root Cause), Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC

### Community 25 - "3. Реализация (How)"
Cohesion: 0.33
Nodes (5): 1. Зачем (Why), 2. Требования (Requirements), 3. Реализация (How), 4. Чеклист верификации, Спецификация: Risk Management & Budget Protection v2

### Community 27 - "Карта проверок проекта (Checks Map): Polymarket-Sim"
Cohesion: 0.40
Nodes (4): Карта проверок проекта (Checks Map): Polymarket-Sim, Когда направление обязательно, Лестница исправления AAR (Fix Ladder), Направления проверок

### Community 31 - "trader.py"
Cohesion: 0.14
Nodes (4): fetch_clob_book(), simulate_clob_buy_and_exit_check(), simulate_clob_sell_shares(), git_sync_snapshot()

## Knowledge Gaps
- **14 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `TestRiskManagementV2` connect `MarketInfo` to `MarketInfo`, `extract_event_key`, `SimDatabase`, `SportsOddsOracle`, `AutoGovernor`, `.run_cycle`, `.test_shadow_candidate_funnel_not_starved`, `GrokCharterPaperTrader`, `._evaluate_market_probability`, `polymarket_api.py`, `Матрица проверок риск-менеджмента (tests_risk.py)`, `Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC`, `.test_multi_category_filter_partitioning`, `calibrate_probability`, `TestRiskManagementV2`, `NewsAndOrderbookOracle`, `.test_dynamic_risk_cap_for_ceiling_contracts`?**
  _High betweenness centrality (0.248) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `TestRiskManagementV2` (e.g. with `AutoGovernor` and `SimDatabase`) actually correct?**
  _`TestRiskManagementV2` has 11 INFERRED edges - model-reasoned connections that need verification._
- **Should `extract_event_key` be split into smaller, more focused modules?**
  _Cohesion score 0.13333333333333333 - nodes in this community are weakly interconnected._
- **Why does `SimDatabase` connect `SimDatabase` to `AutoGovernor`, `MarketInfo`, `.run_cycle`, `oracles.py`, `.test_shadow_candidate_funnel_not_starved`, `GrokCharterPaperTrader`, `._evaluate_market_probability`, `.test_multi_category_filter_partitioning`, `NewsAndOrderbookOracle`, `trader.py`?**
  _High betweenness centrality (0.182) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `SimDatabase` (e.g. with `AutoGovernor` and `generate_reports()`) actually correct?**
  _`SimDatabase` has 11 INFERRED edges - model-reasoned connections that need verification._
- **Should `SimDatabase` be split into smaller, more focused modules?**
  _Cohesion score 0.05327281414237936 - nodes in this community are weakly interconnected._
- **Why does `GrokCharterPaperTrader` connect `GrokCharterPaperTrader` to `MarketInfo`, `SimDatabase`, `SportsOddsOracle`, `AutoGovernor`, `MarketInfo`, `.run_cycle`, `.test_shadow_candidate_funnel_not_starved`, `._evaluate_market_probability`, `Матрица проверок риск-менеджмента (tests_risk.py)`, `.test_multi_category_filter_partitioning`, `3. Реализация (How)`, `TestRiskManagementV2`, `NewsAndOrderbookOracle`, `.test_dynamic_risk_cap_for_ceiling_contracts`, `trader.py`?**
  _High betweenness centrality (0.110) - this node is a cross-community bridge._