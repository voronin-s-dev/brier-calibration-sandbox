# Graph Report - Polymarket-Sim  (2026-12-10)

## Corpus Check
- 37 files · ~238,866 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 4, .db 1, .ini 1)

## Summary
- 540 nodes · 1373 edges · 27 communities (14 shown, 13 thin omitted)
- Extraction: 78% EXTRACTED · 22% INFERRED · 0% AMBIGUOUS · INFERRED: 299 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `237ad751`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- MarketInfo
- extract_event_key
- SimDatabase
- SportsOddsOracle
- AutoGovernor
- 🧠 Реестр авто-доработок и полуавтоматических решений (Auto-Governor)
- 📊 Отчёт симулятора Polymarket (Устав Grok Bot — Демо-счёт)
- README.md
- Polymarket Simulation and Agentic Market Architecture
- MarketInfo
- Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement
- .open_position
- GrokCharterPaperTrader
- main
- trader.py
- Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса
- TestRiskManagementV2
- .test_multi_category_filter_partitioning
- .monitor_and_manage_shadow_positions
- TestRiskManagementV2
- NewsAndOrderbookOracle
- agyfast-rs.md
- simulate_clob_sell_shares

## God Nodes (most connected - your core abstractions)
1. `TestRiskManagementV2` - 89 edges
2. `SimDatabase` - 82 edges
3. `MarketInfo` - 67 edges
4. `GrokCharterPaperTrader` - 64 edges
5. `AutoGovernor` - 30 edges
6. `SportsOddsOracle` - 27 edges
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

## Communities (27 total, 13 thin omitted)

### Community 0 - "MarketInfo"
Cohesion: 0.12
Nodes (3): CryptoOracle, EvaluationResult, MarketInfo

### Community 2 - "extract_event_key"
Cohesion: 0.04
Nodes (17): Карта проверок проекта (Checks Map): Polymarket-Sim, Когда направление обязательно, Лестница исправления AAR (Fix Ladder), Матрица проверок риск-менеджмента (tests_risk.py), Направления проверок, Ведомость, Исправления, Разбор 2026-11-03: Стагнация капитала, фиктивная альфа оракула и паралич слотов (+9 more)

### Community 3 - "SimDatabase"
Cohesion: 0.05
Nodes (16): Ведомость, Исправления, Разбор 2026-11-07: подмена 10-минутного мониторинга уставного бота задержкой бесплатного GitHub Actions, Чем доказано, что ловится, generate_reports(), SimDatabase, Task 1: Shadow Portfolio Database Schema & Access Layer, Task 4: Reporting & Dashboard Integration (+8 more)

### Community 5 - "AutoGovernor"
Cohesion: 0.15
Nodes (6): Ведомость, Исправления, Первопричина (Root Cause), Разбор 2026-11-10: троекратное дублирование уведомления об одобрении доработки #22 в Telegram, AutoGovernor, Task 3: Auto-Governor Tier 2 Shadow Category Unfreeze Rule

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
Cohesion: 0.14
Nodes (5): HighConvictionFactOracle, is_esports_market(), _mk(), _mk(), _mk()

### Community 14 - "Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement"
Cohesion: 0.29
Nodes (6): Acceptance Gates: Polymarket Simulation Daily Audit & Auto-Refinement, Gate 1: Unit & Behavior Risk Tests, Gate 2: Full Test Suite, Gate 3: Auto-Governor & Status Inspection, Gate 4: Knowledge Graph Synchronization, Gate 5: Holdout Scenario Isolation (Judge Gate)

### Community 17 - "main"
Cohesion: 0.08
Nodes (16): Ведомость, Исправления, Первопричина (Root Cause), Разбор 2026-11-11: преждевременная отправка дневного дайджеста в 02:00 ночи сразу после смены даты по UTC, fetch_polymarket_json(), fetch_standard_url(), resolve_secure_ip(), git_sync_snapshot() (+8 more)

### Community 18 - "trader.py"
Cohesion: 0.07
Nodes (10): calibrate_probability(), norm_cdf(), classify_market_category(), extract_resolution_source(), fetch_active_markets(), fetch_market_by_id(), OrderBookSimulation, parse_market_dict() (+2 more)

### Community 19 - "Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса"
Cohesion: 0.40
Nodes (4): Ведомость, Исправления, Разбор 2026-11-07: ложное утверждение об остановке симулятора из-за локального статуса, Чем доказано, что ловится

### Community 24 - ".monitor_and_manage_shadow_positions"
Cohesion: 0.15
Nodes (6): Ведомость, Исправления, Разбор 2026-11-10: сбой циклов из-за отсутствующего поля MIN_HOURS_TO_CLOSE_EXIT при появлении теневых позиций, Чем доказано, что ловится, make_market_info(), TestShadowTrader

### Community 31 - "simulate_clob_sell_shares"
Cohesion: 0.29
Nodes (4): Global Constraints, Shadow Portfolio (Sandbox) Implementation Plan, fetch_clob_book(), simulate_clob_sell_shares()

## Knowledge Gaps
- **13 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `TestRiskManagementV2` connect `TestRiskManagementV2` to `MarketInfo`, `.evaluate`, `extract_event_key`, `SimDatabase`, `SportsOddsOracle`, `AutoGovernor`, `MarketInfo`, `.run_cycle`, `.test_sports_odds_oracle_hungarian_tc_and_saudi_club_matching`, `.test_sports_odds_oracle_fetches_espn_today_tomorrow_dates`, `.open_position`, `GrokCharterPaperTrader`, `main`, `trader.py`, `.test_multi_category_filter_partitioning`, `TestRiskManagementV2`, `NewsAndOrderbookOracle`?**
  _High betweenness centrality (0.246) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `TestRiskManagementV2` (e.g. with `AutoGovernor` and `SimDatabase`) actually correct?**
  _`TestRiskManagementV2` has 11 INFERRED edges - model-reasoned connections that need verification._
- **Should `MarketInfo` be split into smaller, more focused modules?**
  _Cohesion score 0.11904761904761904 - nodes in this community are weakly interconnected._
- **Why does `SimDatabase` connect `SimDatabase` to `MarketInfo`, `extract_event_key`, `AutoGovernor`, `.run_cycle`, `.open_position`, `GrokCharterPaperTrader`, `main`, `trader.py`, `TestRiskManagementV2`, `.test_multi_category_filter_partitioning`, `.monitor_and_manage_shadow_positions`?**
  _High betweenness centrality (0.183) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `SimDatabase` (e.g. with `AutoGovernor` and `generate_reports()`) actually correct?**
  _`SimDatabase` has 11 INFERRED edges - model-reasoned connections that need verification._
- **Should `extract_event_key` be split into smaller, more focused modules?**
  _Cohesion score 0.04336734693877551 - nodes in this community are weakly interconnected._
- **Why does `GrokCharterPaperTrader` connect `GrokCharterPaperTrader` to `MarketInfo`, `extract_event_key`, `SimDatabase`, `SportsOddsOracle`, `AutoGovernor`, `MarketInfo`, `.run_cycle`, `.open_position`, `main`, `trader.py`, `TestRiskManagementV2`, `.test_multi_category_filter_partitioning`, `.monitor_and_manage_shadow_positions`, `TestRiskManagementV2`, `NewsAndOrderbookOracle`, `simulate_clob_sell_shares`?**
  _High betweenness centrality (0.111) - this node is a cross-community bridge._