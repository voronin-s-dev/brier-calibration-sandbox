# Graph Report - Polymarket-Sim  (2026-12-12)

## Corpus Check
- 37 files · ~246,514 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 4, .db 1, .ini 1)

## Summary
- 551 nodes · 1406 edges · 27 communities (16 shown, 11 thin omitted)
- Extraction: 78% EXTRACTED · 22% INFERRED · 0% AMBIGUOUS · INFERRED: 309 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `551d5806`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- MarketInfo
- TestRiskManagementV2
- SimDatabase
- MarketInfo
- AutoGovernor
- 🧠 Реестр авто-доработок и полуавтоматических решений (Auto-Governor)
- 📊 Отчёт симулятора Polymarket (Устав Grok Bot — Демо-счёт)
- README.md
- Polymarket Simulation and Agentic Market Architecture
- .test_mature_consensus_oracle_strict_threshold
- 3. Реализация (How)
- Матрица проверок риск-менеджмента (tests_risk.py)
- Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement
- GrokCharterPaperTrader
- trader.py
- .monitor_and_manage_shadow_positions
- Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса
- EvaluationResult
- Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC
- TestShadowTrader
- TestRiskManagementV2
- NewsAndOrderbookOracle
- agyfast-rs.md
- simulate_clob_buy_and_exit_check

## God Nodes (most connected - your core abstractions)
1. `TestRiskManagementV2` - 94 edges
2. `SimDatabase` - 84 edges
3. `MarketInfo` - 70 edges
4. `GrokCharterPaperTrader` - 66 edges
5. `AutoGovernor` - 30 edges
6. `SportsOddsOracle` - 29 edges
7. `EvaluationResult` - 23 edges
8. `generate_reports()` - 22 edges
9. `WeatherOracle` - 22 edges
10. `main()` - 22 edges

## Surprising Connections (you probably didn't know these)
- `Лестница исправления AAR (Fix Ladder)` --references--> `AutoGovernor`  [INFERRED]
  .agents/aar/checks-map.md → auto_governor.py
- `Shadow Portfolio (Sandbox) Implementation Plan` --references--> `AutoGovernor`  [INFERRED]
  docs/superpowers/plans/2026-10-28-shadow-portfolio.md → auto_governor.py
- `3. Реализация (How)` --references--> `AutoGovernor`  [INFERRED]
  .specs/archive/2026-10-25_risk_management_v2.md → auto_governor.py
- `Global Constraints` --references--> `simulate_clob_sell_shares()`  [INFERRED]
  docs/superpowers/plans/2026-10-28-shadow-portfolio.md → polymarket_api.py
- `Task 2: Shadow Market Evaluation & Position Lifecycle in `trader.py`` --references--> `simulate_clob_sell_shares()`  [INFERRED]
  docs/superpowers/plans/2026-10-28-shadow-portfolio.md → polymarket_api.py

## Import Cycles
- None detected.

## Communities (27 total, 11 thin omitted)

### Community 3 - "SimDatabase"
Cohesion: 0.06
Nodes (15): Ведомость, Исправления, Разбор 2026-11-07: подмена 10-минутного мониторинга уставного бота задержкой бесплатного GitHub Actions, Чем доказано, что ловится, generate_reports(), SimDatabase, Review Focus, Task 1: Shadow Portfolio Database Schema & Access Layer (+7 more)

### Community 4 - "MarketInfo"
Cohesion: 0.05
Nodes (10): HighConvictionFactOracle, is_esports_market(), SportsOddsOracle, MarketInfo, _mk(), _mk(), _mk(), _mk() (+2 more)

### Community 5 - "AutoGovernor"
Cohesion: 0.08
Nodes (13): Карта проверок проекта (Checks Map): Polymarket-Sim, Когда направление обязательно, Лестница исправления AAR (Fix Ladder), Направления проверок, Ведомость, Исправления, Первопричина (Root Cause), Разбор 2026-11-10: троекратное дублирование уведомления об одобрении доработки #22 в Telegram (+5 more)

### Community 6 - "🧠 Реестр авто-доработок и полуавтоматических решений (Auto-Governor)"
Cohesion: 0.25
Nodes (7): 🛠️ История применённых авто-фиксов и одобренных правок (27), 🟡 Ожидают твоего решения (Полуавтоматический режим: 1), ⚪ Отклонённые и утратившие актуальность предложения (12), Предложение #34: Разморозка категории Crypto: стабильный плюс в песочнице ($+6.78) (`TIER_2_CALIBRATION`), 🧠 Реестр авто-доработок и полуавтоматических решений (Auto-Governor), 🧪 Результаты теневой песочницы (Shadow Sandbox), ⚙️ Текущие активные параметры риск-менеджмента

### Community 7 - "📊 Отчёт симулятора Polymarket (Устав Grok Bot — Демо-счёт)"
Cohesion: 0.29
Nodes (6): Доходность по замороженным категориям (Песочница), 📂 Открытые позиции (0 / 8), 📊 Отчёт симулятора Polymarket (Устав Grok Bot — Демо-счёт), 🔍 Последние проверенные кандидаты и фильтр стакана CLOB, 💰 Состояние виртуального портфеля, 🧪 Теневая песочница (Shadow Sandbox)

### Community 9 - "Polymarket Simulation and Agentic Market Architecture"
Cohesion: 0.33
Nodes (5): 1. Multi-Agent Role Decomposition, 2. Scraping and Resource Optimization (Obscura Integration), 3. Simulation Verification (Unlazy Integration), 4. Holdout Scenario Isolation (Judge Gate), Polymarket Simulation and Agentic Market Architecture

### Community 10 - ".test_mature_consensus_oracle_strict_threshold"
Cohesion: 0.18
Nodes (4): Ведомость, Исправления, Разбор 2026-11-03: Стагнация капитала, фиктивная альфа оракула и паралич слотов, Чем доказано, что ловится

### Community 12 - "3. Реализация (How)"
Cohesion: 0.33
Nodes (5): 1. Зачем (Why), 2. Требования (Requirements), 3. Реализация (How), 4. Чеклист верификации, Спецификация: Risk Management & Budget Protection v2

### Community 14 - "Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement"
Cohesion: 0.29
Nodes (6): Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement, Gate 1: Unit & Behavior Risk Tests, Gate 2: Full Test Suite, Gate 3: Auto-Governor & Status Inspection, Gate 4: Knowledge Graph Synchronization, Gate 5: Holdout Scenario Isolation (Judge Gate)

### Community 17 - "trader.py"
Cohesion: 0.05
Nodes (14): fetch_polymarket_json(), fetch_standard_url(), resolve_secure_ip(), calibrate_probability(), classify_market_category(), extract_resolution_source(), fetch_active_markets(), parse_market_dict() (+6 more)

### Community 18 - ".monitor_and_manage_shadow_positions"
Cohesion: 0.19
Nodes (5): Ведомость, Исправления, Разбор 2026-11-10: сбой циклов из-за отсутствующего поля MIN_HOURS_TO_CLOSE_EXIT при появлении теневых позиций, Чем доказано, что ловится, fetch_market_by_id()

### Community 19 - "Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса"
Cohesion: 0.40
Nodes (4): Ведомость, Исправления, Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса, Чем доказано, что ловится

### Community 20 - "EvaluationResult"
Cohesion: 0.11
Nodes (6): EvaluationResult, OrderBookSimulation, make_market(), TestE2EShadowPortfolio, side_effect_buy(), side_effect_eval()

### Community 22 - "Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC"
Cohesion: 0.24
Nodes (6): Ведомость, Исправления, Первопричина (Root Cause), Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC, check_and_send_daily_digest(), _plural_deals()

### Community 24 - "TestShadowTrader"
Cohesion: 0.24
Nodes (3): Task 2: Shadow Market Evaluation & Position Lifecycle in `trader.py`, make_market_info(), TestShadowTrader

### Community 31 - "simulate_clob_buy_and_exit_check"
Cohesion: 0.18
Nodes (5): Global Constraints, Shadow Portfolio (Sandbox) Implementation Plan, fetch_clob_book(), simulate_clob_buy_and_exit_check(), simulate_clob_sell_shares()

## Knowledge Gaps
- **11 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `TestRiskManagementV2` connect `TestRiskManagementV2` to `MarketInfo`, `.get_open_positions`, `SimDatabase`, `MarketInfo`, `AutoGovernor`, `.test_mature_consensus_oracle_strict_threshold`, `.run_cycle`, `Матрица проверок риск-менеджмента (tests_risk.py)`, `.open_position`, `GrokCharterPaperTrader`, `trader.py`, `.monitor_and_manage_shadow_positions`, `EvaluationResult`, `Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC`, `TestRiskManagementV2`, `NewsAndOrderbookOracle`?**
  _High betweenness centrality (0.255) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `TestRiskManagementV2` (e.g. with `AutoGovernor` and `SimDatabase`) actually correct?**
  _`TestRiskManagementV2` has 11 INFERRED edges - model-reasoned connections that need verification._
- **Should `TestRiskManagementV2` be split into smaller, more focused modules?**
  _Cohesion score 0.08 - nodes in this community are weakly interconnected._
- **Why does `SimDatabase` connect `SimDatabase` to `.get_open_positions`, `TestRiskManagementV2`, `MarketInfo`, `AutoGovernor`, `.test_mature_consensus_oracle_strict_threshold`, `.run_cycle`, `.open_position`, `GrokCharterPaperTrader`, `trader.py`, `.monitor_and_manage_shadow_positions`, `EvaluationResult`, `TestShadowTrader`?**
  _High betweenness centrality (0.182) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `SimDatabase` (e.g. with `AutoGovernor` and `generate_reports()`) actually correct?**
  _`SimDatabase` has 11 INFERRED edges - model-reasoned connections that need verification._
- **Should `SimDatabase` be split into smaller, more focused modules?**
  _Cohesion score 0.05877167205406994 - nodes in this community are weakly interconnected._
- **Why does `GrokCharterPaperTrader` connect `GrokCharterPaperTrader` to `MarketInfo`, `.get_open_positions`, `TestRiskManagementV2`, `SimDatabase`, `MarketInfo`, `AutoGovernor`, `.test_mature_consensus_oracle_strict_threshold`, `.run_cycle`, `3. Реализация (How)`, `Матрица проверок риск-менеджмента (tests_risk.py)`, `.open_position`, `trader.py`, `.monitor_and_manage_shadow_positions`, `EvaluationResult`, `TestShadowTrader`, `TestRiskManagementV2`, `NewsAndOrderbookOracle`, `simulate_clob_buy_and_exit_check`?**
  _High betweenness centrality (0.110) - this node is a cross-community bridge._