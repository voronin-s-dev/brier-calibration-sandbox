# 📊 Отчёт симулятора Polymarket (Устав Grok Bot — Демо-счёт)
**Обновлено:** `2026-12-19 12:01:10 UTC`

## 💰 Состояние виртуального портфеля
| Показатель | Значение | Правило устава |
| :--- | :--- | :--- |
| **Стартовый капитал** | `$50.00 USDC` | Не добавлять деньги |
| **Текущий баланс (Equity)** | **`$24.28 USDC`** (`-25.72$` / `-51.45%`) | Cash + Mark-to-Market по CLOB Bid |
| **Свободный кэш / В сделках** | `$23.29` / `$0.99 USDC` | До 8 открытых позиций, макс 8% банка |
| **Цель окупаемости подписки** | `$-25.72 / $60.00` (`0.0%`) | Цель: +$60.00 в месяц |
| **Просадка от пика (Текущая / Макс)** | `38.21%` / `39.80%` (Пик: `$39.29`) | Стоп-кран при просадке 40% |
| **Закрытых сделок / Win Rate** | `246` / `64.6%` | Brier Score: `0.2280` |

## 📂 Открытые позиции (1 / 8)
| # | Рынок | Кат. | Исход | Вход (Ask VWAP) | Текущий Bid | Оценка бота | Размер ($) | Нереализ. PnL | Источник |
| :- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| #248 | Spread: RB Leipzig (-3.5) | Sports | **NO** | `0.920` | `0.910` | `97.5%` | `$1.00` | `$-0.01` | https://www.bundesliga.com/en/ |

## 🧪 Теневая песочница (Shadow Sandbox)
| Показатель | Значение |
| :--- | :--- |
| **Виртуальный баланс (Equity)** | **`$39.30 USDC`** |
| **Свободный кэш / В сделках** | `$39.30` / `$0.00 USDC` |
| **Открытых позиций** | `0 / 5` |
| **Текущая просадка** | `40.45%` |

### Доходность по замороженным категориям (Песочница)
| Категория | Сделок | PnL | Win Rate |
| :--- | :--- | :--- | :--- |
| **Crypto** | `393` | `-$10.12` | `53%` |
| **Geopolitics** | `8` | `+$1.02` | `62%` |
| **Macro** | `20` | `+$1.97` | `65%` |
| **Other** | `22` | `-$2.20` | `41%` |
| **Weather** | `5` | `-$1.37` | `0%` |

## 🔍 Последние проверенные кандидаты и фильтр стакана CLOB
| Рынок | Кат. | Сторона | Оценка бота | Цена Ask | Перекос (Edge) | Проскальзывание CLOB | Решение |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Spread: RB Leipzig (-3.5) | Sports | NO | `97.5%` | `92.0%` | `+5.5 п.п.` | `1.00%` | EXECUTED BUY #248 ($1.00 @ 0.9200) |
| Spread: FC Bayern München (-4.5) | Sports | NO | `97.5%` | `93.0%` | `+4.5 п.п.` | `3.00%` | REJECTED: Net EV edge +1.5 pp < 1.5 pp (Gross +4.5 pp - Slippage 3.00%) |
| Spread: FC Bayern München (-4.5) | Sports | NO | `97.5%` | `93.0%` | `+4.5 п.п.` | `10.00%` | REJECTED: Net EV edge -5.5 pp < 1.5 pp (Gross +4.5 pp - Slippage 10.00%) |
| Spread: FC Bayern München (-4.5) | Sports | NO | `97.5%` | `93.0%` | `+4.5 п.п.` | `9.00%` | REJECTED: Net EV edge -4.5 pp < 1.5 pp (Gross +4.5 pp - Slippage 9.00%) |
| Spread: FC Bayern München (-4.5) | Sports | NO | `97.5%` | `93.0%` | `+4.5 п.п.` | `8.00%` | REJECTED: Net EV edge -3.5 pp < 1.5 pp (Gross +4.5 pp - Slippage 8.00%) |
| Spread: FC Bayern München (-4.5) | Sports | NO | `97.5%` | `93.0%` | `+4.5 п.п.` | `3.00%` | REJECTED: Net EV edge +1.5 pp < 1.5 pp (Gross +4.5 pp - Slippage 3.00%) |
| Spread: FC Bayern München (-4.5) | Sports | NO | `97.5%` | `93.0%` | `+4.5 п.п.` | `3.00%` | REJECTED: Net EV edge +1.5 pp < 1.5 pp (Gross +4.5 pp - Slippage 3.00%) |
| Spread: FC Bayern München (-4.5) | Sports | NO | `97.5%` | `93.0%` | `+4.5 п.п.` | `2.00%` | REJECTED: Contract price $0.930 outside sweet spot [$0.70, $0.92] |
| Spread: FC Bayern München (-4.5) | Sports | NO | `97.5%` | `93.0%` | `+4.5 п.п.` | `3.00%` | REJECTED: Net EV edge +1.5 pp < 1.5 pp (Gross +4.5 pp - Slippage 3.00%) |
| Spread: FC Bayern München (-4.5) | Sports | NO | `97.5%` | `93.0%` | `+4.5 п.п.` | `5.00%` | REJECTED: Net EV edge -0.5 pp < 1.5 pp (Gross +4.5 pp - Slippage 5.00%) |
| Spread: FC Bayern München (-4.5) | Sports | NO | `97.5%` | `93.0%` | `+4.5 п.п.` | `4.00%` | REJECTED: Net EV edge +0.5 pp < 1.5 pp (Gross +4.5 pp - Slippage 4.00%) |
| Spread: FC Bayern München (-4.5) | Sports | NO | `97.5%` | `93.0%` | `+4.5 п.п.` | `1.00%` | REJECTED: Contract price $0.930 outside sweet spot [$0.70, $0.92] |
| Spread: FC Bayern München (-4.5) | Sports | NO | `97.5%` | `93.0%` | `+4.5 п.п.` | `3.00%` | REJECTED: Net EV edge +1.5 pp < 1.5 pp (Gross +4.5 pp - Slippage 3.00%) |
| Wizards vs. Celtics | Sports | NO | `75.4%` | `72.0%` | `+3.4 п.п.` | `1.00%` | EXECUTED BUY #247 ($1.16 @ 0.7200) |
| Will FC Bayern München vs. SK Slavia Praha end in  | Sports | NO | `96.5%` | `90.0%` | `+6.5 п.п.` | `1.00%` | EXECUTED BUY #246 ($1.00 @ 0.9000) |
| Will Athletic Club win on 2026-10-10? | Sports | NO | `79.3%` | `61.0%` | `+18.3 п.п.` | `1.00%` | REJECTED: Contract price $0.610 outside sweet spot [$0.70, $0.92] |
| Will Athletic Club win on 2026-10-10? | Sports | NO | `79.3%` | `61.0%` | `+18.3 п.п.` | `3.00%` | REJECTED: Contract price $0.610 outside sweet spot [$0.70, $0.92] |
| Will Athletic Club win on 2026-10-10? | Sports | NO | `79.3%` | `60.0%` | `+19.3 п.п.` | `2.00%` | REJECTED: Contract price $0.600 outside sweet spot [$0.70, $0.92] |
