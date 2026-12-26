# Graph Report - Polymarket-Sim  (2026-12-26)

## Corpus Check
- 37 files · ~298,828 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 4, .db 1, .ini 1)

## Summary
- 569 nodes · 1463 edges · 36 communities (19 shown, 17 thin omitted)
- Extraction: 78% EXTRACTED · 22% INFERRED · 0% AMBIGUOUS · INFERRED: 321 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `773559b4`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- TestRiskManagementV2
- GrokCharterPaperTrader
- CryptoOracle
- SimDatabase
- MarketInfo
- AutoGovernor
- 🧠 Реестр авто-доработок и полуавтоматических решений (Auto-Governor)
- 📊 Отчёт симулятора Polymarket (Устав Grok Bot — Демо-счёт)
- README.md
- Polymarket Simulation and Agentic Market Architecture
- polymarket_api.py
- main
- Матрица проверок риск-менеджмента (tests_risk.py)
- Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement
- EvaluationResult
- http_tls.py
- test_shadow_trader.py
- Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса
- extract_event_key
- telegram_notify.py
- .run_cycle
- .test_shadow_candidate_funnel_not_starved
- ._evaluate_market_probability
- TestRiskManagementV2
- SportsOddsOracle
- NewsAndOrderbookOracle
- agyfast-rs.md
- .partition_markets
- oracles.py
- .test_shadow_position_active_time_exit
- 3. Реализация (How)
- Карта проверок проекта (Checks Map): Polymarket-Sim
- TestHoldoutInvariants

## God Nodes (most connected - your core abstractions)
1. `TestRiskManagementV2` - 101 edges
2. `SimDatabase` - 88 edges
3. `MarketInfo` - 76 edges
4. `GrokCharterPaperTrader` - 69 edges
5. `SportsOddsOracle` - 33 edges
6. `AutoGovernor` - 31 edges
7. `EvaluationResult` - 24 edges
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
- `Исправления` --references--> `main()`  [INFERRED]
  .agents/aar/runs/2026-11-10-shadow-missing-attribute-time-exit-aar.md → run_sim.py
- `Ведомость` --references--> `send_telegram_alert()`  [INFERRED]
  .agents/aar/runs/2026-11-10-duplicate-telegram-approval-alerts-aar.md → telegram_notify.py

## Import Cycles
- None detected.

## Communities (36 total, 17 thin omitted)

### Community 1 - "GrokCharterPaperTrader"
Cohesion: 0.16
Nodes (5): EvaluationResult, OrderBookSimulation, TestE2EShadowPortfolio, side_effect_buy(), GrokCharterPaperTrader

### Community 3 - "SimDatabase"
Cohesion: 0.05
Nodes (15): Ведомость, Исправления, Разбор 2026-11-07: подмена 10-минутного мониторинга уставного бота задержкой бесплатного GitHub Actions, Чем доказано, что ловится, generate_reports(), SimDatabase, Review Focus, Task 1: Shadow Portfolio Database Schema & Access Layer (+7 more)

### Community 4 - "MarketInfo"
Cohesion: 0.17
Nodes (5): HighConvictionFactOracle, MarketInfo, _mk(), _mk(), _mk()

### Community 5 - "AutoGovernor"
Cohesion: 0.11
Nodes (7): Ведомость, Исправления, Первопричина (Root Cause), Разбор 2026-11-10: троекратное дублирование уведомления об одобрении доработки #22 в Telegram, AutoGovernor, Global Constraints, Shadow Portfolio (Sandbox) Implementation Plan

### Community 6 - "🧠 Реестр авто-доработок и полуавтоматических решений (Auto-Governor)"
Cohesion: 0.25
Nodes (7): 🛠️ История применённых авто-фиксов и одобренных правок (27), 🟡 Ожидают твоего решения (Полуавтоматический режим: 1), ⚪ Отклонённые и утратившие актуальность предложения (12), Предложение #34: Разморозка категории Crypto: стабильный плюс в песочнице ($+6.78) (`TIER_2_CALIBRATION`), 🧠 Реестр авто-доработок и полуавтоматических решений (Auto-Governor), 🧪 Результаты теневой песочницы (Shadow Sandbox), ⚙️ Текущие активные параметры риск-менеджмента

### Community 7 - "📊 Отчёт симулятора Polymarket (Устав Grok Bot — Демо-счёт)"
Cohesion: 0.29
Nodes (6): Доходность по замороженным категориям (Песочница), 📂 Открытые позиции (0 / 8), 📊 Отчёт симулятора Polymarket (Устав Grok Bot — Демо-счёт), 🔍 Последние проверенные кандидаты и фильтр стакана CLOB, 💰 Состояние виртуального портфеля, 🧪 Теневая песочница (Shadow Sandbox)

### Community 9 - "Polymarket Simulation and Agentic Market Architecture"
Cohesion: 0.33
Nodes (5): 1. Multi-Agent Role Decomposition, 2. Scraping and Resource Optimization (Obscura Integration), 3. Simulation Verification (Unlazy Integration), 4. Holdout Scenario Isolation (Judge Gate), Polymarket Simulation and Agentic Market Architecture

### Community 10 - "polymarket_api.py"
Cohesion: 0.14
Nodes (5): classify_market_category(), extract_resolution_source(), fetch_active_markets(), fetch_market_by_id(), parse_market_dict()

### Community 12 - "main"
Cohesion: 0.18
Nodes (4): git_sync_snapshot(), main(), load_token_from_env(), trigger_workflow()

### Community 14 - "Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement"
Cohesion: 0.29
Nodes (6): Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement, Gate 1: Unit & Behavior Risk Tests, Gate 2: Full Test Suite, Gate 3: Auto-Governor & Status Inspection, Gate 4: Knowledge Graph Synchronization, Gate 5: Holdout Scenario Isolation (Judge Gate)

### Community 16 - "http_tls.py"
Cohesion: 0.19
Nodes (4): fetch_polymarket_json(), fetch_standard_url(), resolve_secure_ip(), fetch_clob_book()

### Community 18 - "test_shadow_trader.py"
Cohesion: 0.15
Nodes (3): simulate_clob_buy_and_exit_check(), make_market_info(), TestShadowTrader

### Community 19 - "Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса"
Cohesion: 0.40
Nodes (4): Ведомость, Исправления, Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса, Чем доказано, что ловится

### Community 22 - "telegram_notify.py"
Cohesion: 0.13
Nodes (9): Ведомость, Исправления, Первопричина (Root Cause), Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC, check_and_send_daily_digest(), _load_env_fallback(), notify_position_closed(), _plural_deals() (+1 more)

### Community 24 - ".test_shadow_candidate_funnel_not_starved"
Cohesion: 0.20
Nodes (5): Ведомость, Исправления, Разбор 2026-11-03: Стагнация капитала, фиктивная альфа оракула и паралич слотов, Чем доказано, что ловится, _mk()

### Community 30 - ".partition_markets"
Cohesion: 0.22
Nodes (3): _mk(), _is_unevaluable_sports_slot(), _priority_key()

### Community 32 - ".test_shadow_position_active_time_exit"
Cohesion: 0.38
Nodes (4): Ведомость, Исправления, Разбор 2026-11-10: сбой циклов из-за отсутствующего поля MIN_HOURS_TO_CLOSE_EXIT при появлении теневых позиций, Чем доказано, что ловится

### Community 33 - "3. Реализация (How)"
Cohesion: 0.33
Nodes (5): 1. Зачем (Why), 2. Требования (Requirements), 3. Реализация (How), 4. Чеклист верификации, Спецификация: Risk Management & Budget Protection v2

### Community 34 - "Карта проверок проекта (Checks Map): Polymarket-Sim"
Cohesion: 0.40
Nodes (4): Карта проверок проекта (Checks Map): Polymarket-Sim, Когда направление обязательно, Лестница исправления AAR (Fix Ladder), Направления проверок

## Knowledge Gaps
- **17 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `TestRiskManagementV2` connect `TestRiskManagementV2` to `GrokCharterPaperTrader`, `CryptoOracle`, `SimDatabase`, `MarketInfo`, `AutoGovernor`, `polymarket_api.py`, `.run_cycle`, `Матрица проверок риск-менеджмента (tests_risk.py)`, `trader.py`, `.open_position`, `extract_event_key`, `telegram_notify.py`, `.test_shadow_candidate_funnel_not_starved`, `._evaluate_market_probability`, `TestRiskManagementV2`, `SportsOddsOracle`, `NewsAndOrderbookOracle`, `.partition_markets`?**
  _High betweenness centrality (0.263) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `TestRiskManagementV2` (e.g. with `AutoGovernor` and `SimDatabase`) actually correct?**
  _`TestRiskManagementV2` has 11 INFERRED edges - model-reasoned connections that need verification._
- **Should `TestRiskManagementV2` be split into smaller, more focused modules?**
  _Cohesion score 0.125 - nodes in this community are weakly interconnected._
- **Why does `SimDatabase` connect `SimDatabase` to `TestRiskManagementV2`, `GrokCharterPaperTrader`, `MarketInfo`, `AutoGovernor`, `main`, `trader.py`, `test_shadow_trader.py`, `.open_position`, `.test_shadow_candidate_funnel_not_starved`, `._evaluate_market_probability`, `NewsAndOrderbookOracle`, `.partition_markets`?**
  _High betweenness centrality (0.182) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `SimDatabase` (e.g. with `AutoGovernor` and `generate_reports()`) actually correct?**
  _`SimDatabase` has 11 INFERRED edges - model-reasoned connections that need verification._
- **Should `SimDatabase` be split into smaller, more focused modules?**
  _Cohesion score 0.05087719298245614 - nodes in this community are weakly interconnected._
- **Why does `MarketInfo` connect `MarketInfo` to `TestRiskManagementV2`, `GrokCharterPaperTrader`, `CryptoOracle`, `SimDatabase`, `AutoGovernor`, `polymarket_api.py`, `EvaluationResult`, `trader.py`, `test_shadow_trader.py`, `.open_position`, `.run_cycle`, `.test_shadow_candidate_funnel_not_starved`, `._evaluate_market_probability`, `TestRiskManagementV2`, `SportsOddsOracle`, `NewsAndOrderbookOracle`, `.partition_markets`, `oracles.py`?**
  _High betweenness centrality (0.111) - this node is a cross-community bridge._