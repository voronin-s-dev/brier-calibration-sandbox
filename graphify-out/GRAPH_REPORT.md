# Graph Report - Polymarket-Sim  (2026-12-23)

## Corpus Check
- 37 files · ~287,895 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 4, .db 1, .ini 1)

## Summary
- 565 nodes · 1448 edges · 27 communities (15 shown, 12 thin omitted)
- Extraction: 78% EXTRACTED · 22% INFERRED · 0% AMBIGUOUS · INFERRED: 319 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `67096d12`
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
- Матрица проверок риск-менеджмента (tests_risk.py)
- Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement
- EvaluationResult
- trader.py
- .monitor_and_manage_shadow_positions
- Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса
- Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC
- .run_cycle
- TestRiskManagementV2
- SportsOddsOracle
- NewsAndOrderbookOracle
- agyfast-rs.md

## God Nodes (most connected - your core abstractions)
1. `TestRiskManagementV2` - 99 edges
2. `SimDatabase` - 87 edges
3. `MarketInfo` - 74 edges
4. `GrokCharterPaperTrader` - 68 edges
5. `SportsOddsOracle` - 33 edges
6. `AutoGovernor` - 31 edges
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
- `Исправления` --references--> `main()`  [INFERRED]
  .agents/aar/runs/2026-11-10-shadow-missing-attribute-time-exit-aar.md → run_sim.py

## Import Cycles
- None detected.

## Communities (27 total, 12 thin omitted)

### Community 1 - "GrokCharterPaperTrader"
Cohesion: 0.15
Nodes (4): OrderBookSimulation, TestE2EShadowPortfolio, side_effect_buy(), GrokCharterPaperTrader

### Community 3 - "SimDatabase"
Cohesion: 0.05
Nodes (15): Ведомость, Исправления, Разбор 2026-11-07: подмена 10-минутного мониторинга уставного бота задержкой бесплатного GitHub Actions, Чем доказано, что ловится, generate_reports(), SimDatabase, Review Focus, Task 1: Shadow Portfolio Database Schema & Access Layer (+7 more)

### Community 4 - "MarketInfo"
Cohesion: 0.14
Nodes (6): HighConvictionFactOracle, is_esports_market(), MarketInfo, _mk(), _mk(), _mk()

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

### Community 13 - "Матрица проверок риск-менеджмента (tests_risk.py)"
Cohesion: 0.05
Nodes (17): Карта проверок проекта (Checks Map): Polymarket-Sim, Когда направление обязательно, Лестница исправления AAR (Fix Ladder), Матрица проверок риск-менеджмента (tests_risk.py), Направления проверок, Ведомость, Исправления, Разбор 2026-11-03: Стагнация капитала, фиктивная альфа оракула и паралич слотов (+9 more)

### Community 14 - "Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement"
Cohesion: 0.29
Nodes (6): Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement, Gate 1: Unit & Behavior Risk Tests, Gate 2: Full Test Suite, Gate 3: Auto-Governor & Status Inspection, Gate 4: Knowledge Graph Synchronization, Gate 5: Holdout Scenario Isolation (Judge Gate)

### Community 15 - "EvaluationResult"
Cohesion: 0.25
Nodes (3): EvaluationResult, make_market(), side_effect_eval()

### Community 17 - "trader.py"
Cohesion: 0.05
Nodes (19): fetch_polymarket_json(), fetch_standard_url(), resolve_secure_ip(), classify_market_category(), extract_resolution_source(), fetch_active_markets(), fetch_market_by_id(), parse_market_dict() (+11 more)

### Community 18 - ".monitor_and_manage_shadow_positions"
Cohesion: 0.10
Nodes (9): Ведомость, Исправления, Разбор 2026-11-10: сбой циклов из-за отсутствующего поля MIN_HOURS_TO_CLOSE_EXIT при появлении теневых позиций, Чем доказано, что ловится, make_market_info(), TestShadowTrader, _mk(), _is_unevaluable_sports_slot() (+1 more)

### Community 19 - "Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса"
Cohesion: 0.40
Nodes (4): Ведомость, Исправления, Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса, Чем доказано, что ловится

### Community 22 - "Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC"
Cohesion: 0.29
Nodes (4): Ведомость, Исправления, Первопричина (Root Cause), Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC

### Community 23 - ".run_cycle"
Cohesion: 0.16
Nodes (4): Task 2: Shadow Market Evaluation & Position Lifecycle in `trader.py`, fetch_clob_book(), simulate_clob_buy_and_exit_check(), simulate_clob_sell_shares()

## Knowledge Gaps
- **12 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `TestRiskManagementV2` connect `TestRiskManagementV2` to `GrokCharterPaperTrader`, `CryptoOracle`, `SimDatabase`, `MarketInfo`, `AutoGovernor`, `.evaluate`, `.run_cycle`, `.get_open_positions`, `Матрица проверок риск-менеджмента (tests_risk.py)`, `EvaluationResult`, `.is_social_mention_count_trap`, `trader.py`, `.monitor_and_manage_shadow_positions`, `.open_position`, `Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC`, `TestRiskManagementV2`, `SportsOddsOracle`, `NewsAndOrderbookOracle`?**
  _High betweenness centrality (0.261) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `TestRiskManagementV2` (e.g. with `AutoGovernor` and `SimDatabase`) actually correct?**
  _`TestRiskManagementV2` has 11 INFERRED edges - model-reasoned connections that need verification._
- **Should `TestRiskManagementV2` be split into smaller, more focused modules?**
  _Cohesion score 0.07692307692307693 - nodes in this community are weakly interconnected._
- **Why does `SimDatabase` connect `SimDatabase` to `TestRiskManagementV2`, `GrokCharterPaperTrader`, `CryptoOracle`, `MarketInfo`, `AutoGovernor`, `.get_open_positions`, `Матрица проверок риск-менеджмента (tests_risk.py)`, `EvaluationResult`, `trader.py`, `.monitor_and_manage_shadow_positions`, `.open_position`?**
  _High betweenness centrality (0.183) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `SimDatabase` (e.g. with `AutoGovernor` and `generate_reports()`) actually correct?**
  _`SimDatabase` has 11 INFERRED edges - model-reasoned connections that need verification._
- **Should `CryptoOracle` be split into smaller, more focused modules?**
  _Cohesion score 0.1437908496732026 - nodes in this community are weakly interconnected._
- **Why does `MarketInfo` connect `MarketInfo` to `TestRiskManagementV2`, `GrokCharterPaperTrader`, `CryptoOracle`, `SimDatabase`, `AutoGovernor`, `.evaluate`, `.get_open_positions`, `Матрица проверок риск-менеджмента (tests_risk.py)`, `EvaluationResult`, `trader.py`, `.monitor_and_manage_shadow_positions`, `.open_position`, `.run_cycle`, `TestRiskManagementV2`, `SportsOddsOracle`, `NewsAndOrderbookOracle`?**
  _High betweenness centrality (0.109) - this node is a cross-community bridge._