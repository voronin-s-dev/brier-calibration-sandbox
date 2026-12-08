# 📊 Отчёт симулятора Polymarket (Устав Grok Bot — Демо-счёт)
**Обновлено:** `2026-12-08 13:19:29 UTC`

## 💰 Состояние виртуального портфеля
| Показатель | Значение | Правило устава |
| :--- | :--- | :--- |
| **Стартовый капитал** | `$50.00 USDC` | Не добавлять деньги |
| **Текущий баланс (Equity)** | **`$23.85 USDC`** (`-26.15$` / `-52.29%`) | Cash + Mark-to-Market по CLOB Bid |
| **Свободный кэш / В сделках** | `$22.88` / `$0.98 USDC` | До 8 открытых позиций, макс 8% банка |
| **Цель окупаемости подписки** | `$-26.15 / $60.00` (`0.0%`) | Цель: +$60.00 в месяц |
| **Просадка от пика (Текущая / Макс)** | `39.29%` / `39.29%` (Пик: `$39.29`) | Стоп-кран при просадке 40% |
| **Закрытых сделок / Win Rate** | `244` / `64.3%` | Brier Score: `0.2280` |

## 📂 Открытые позиции (1 / 8)
| # | Рынок | Кат. | Исход | Вход (Ask VWAP) | Текущий Bid | Оценка бота | Размер ($) | Нереализ. PnL | Источник |
| :- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| #246 | Will FC Bayern München vs. SK Slavia Praha end in a dra | Sports | **NO** | `0.900` | `0.880` | `96.5%` | `$1.00` | `$-0.02` | https://www.uefa.com/ |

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
| Will FC Bayern München vs. SK Slavia Praha end in  | Sports | NO | `96.5%` | `90.0%` | `+6.5 п.п.` | `1.00%` | EXECUTED BUY #246 ($1.00 @ 0.9000) |
| Will Athletic Club win on 2026-10-10? | Sports | NO | `79.3%` | `61.0%` | `+18.3 п.п.` | `1.00%` | REJECTED: Contract price $0.610 outside sweet spot [$0.70, $0.92] |
| Will Athletic Club win on 2026-10-10? | Sports | NO | `79.3%` | `61.0%` | `+18.3 п.п.` | `3.00%` | REJECTED: Contract price $0.610 outside sweet spot [$0.70, $0.92] |
| Will Athletic Club win on 2026-10-10? | Sports | NO | `79.3%` | `60.0%` | `+19.3 п.п.` | `2.00%` | REJECTED: Contract price $0.600 outside sweet spot [$0.70, $0.92] |
| Will Athletic Club win on 2026-10-10? | Sports | NO | `79.3%` | `59.0%` | `+20.3 п.п.` | `2.00%` | REJECTED: Contract price $0.590 outside sweet spot [$0.70, $0.92] |
| Will Athletic Club win on 2026-10-10? | Sports | NO | `79.3%` | `59.0%` | `+20.3 п.п.` | `2.00%` | REJECTED: Contract price $0.590 outside sweet spot [$0.70, $0.92] |
| Will Athletic Club win on 2026-10-10? | Sports | NO | `79.3%` | `59.0%` | `+20.3 п.п.` | `2.00%` | REJECTED: Contract price $0.590 outside sweet spot [$0.70, $0.92] |
| Will ADO Den Haag win on 2026-12-06? | Sports | YES | `87.2%` | `1.9%` | `+85.3 п.п.` | `1.56%` | REJECTED: Contract price $0.019 outside sweet spot [$0.70, $0.92] |
| Will ADO Den Haag vs. SBV Excelsior end in a draw? | Sports | NO | `70.5%` | `5.7%` | `+64.8 п.п.` | `3.20%` | REJECTED: Contract price $0.057 outside sweet spot [$0.70, $0.92] |
| Will ADO Den Haag win on 2026-12-06? | Sports | YES | `87.2%` | `1.9%` | `+85.3 п.п.` | `1.56%` | REJECTED: Contract price $0.019 outside sweet spot [$0.70, $0.92] |
| Will ADO Den Haag vs. SBV Excelsior end in a draw? | Sports | NO | `70.5%` | `5.7%` | `+64.8 п.п.` | `3.20%` | REJECTED: Contract price $0.057 outside sweet spot [$0.70, $0.92] |
| Will ADO Den Haag win on 2026-12-06? | Sports | YES | `87.2%` | `1.9%` | `+85.3 п.п.` | `1.56%` | REJECTED: Contract price $0.019 outside sweet spot [$0.70, $0.92] |
| Will ADO Den Haag vs. SBV Excelsior end in a draw? | Sports | NO | `70.5%` | `5.6%` | `+64.9 п.п.` | `3.37%` | REJECTED: Contract price $0.056 outside sweet spot [$0.70, $0.92] |
| Will ADO Den Haag vs. SBV Excelsior end in a draw? | Sports | NO | `70.5%` | `5.7%` | `+64.8 п.п.` | `3.18%` | REJECTED: Contract price $0.057 outside sweet spot [$0.70, $0.92] |
| Will ADO Den Haag vs. SBV Excelsior end in a draw? | Sports | NO | `70.5%` | `5.6%` | `+64.9 п.п.` | `3.12%` | REJECTED: Contract price $0.056 outside sweet spot [$0.70, $0.92] |
| Will ADO Den Haag vs. SBV Excelsior end in a draw? | Sports | NO | `70.5%` | `5.6%` | `+64.9 п.п.` | `3.30%` | REJECTED: Contract price $0.056 outside sweet spot [$0.70, $0.92] |
| Will ADO Den Haag win on 2026-12-06? | Sports | YES | `87.2%` | `2.5%` | `+84.7 п.п.` | `1.47%` | REJECTED: Contract price $0.025 outside sweet spot [$0.70, $0.92] |
| Will ADO Den Haag vs. SBV Excelsior end in a draw? | Sports | NO | `70.5%` | `2.6%` | `+67.9 п.п.` | `0.60%` | REJECTED: Contract price $0.026 outside sweet spot [$0.70, $0.92] |
