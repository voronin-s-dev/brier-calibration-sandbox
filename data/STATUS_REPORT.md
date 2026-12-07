# 📊 Отчёт симулятора Polymarket (Устав Grok Bot — Демо-счёт)
**Обновлено:** `2026-12-07 23:01:20 UTC`

## 💰 Состояние виртуального портфеля
| Показатель | Значение | Правило устава |
| :--- | :--- | :--- |
| **Стартовый капитал** | `$50.00 USDC` | Не добавлять деньги |
| **Текущий баланс (Equity)** | **`$23.88 USDC`** (`-26.12$` / `-52.25%`) | Cash + Mark-to-Market по CLOB Bid |
| **Свободный кэш / В сделках** | `$23.88` / `$0.00 USDC` | До 8 открытых позиций, макс 8% банка |
| **Цель окупаемости подписки** | `$-26.12 / $60.00` (`0.0%`) | Цель: +$60.00 в месяц |
| **Просадка от пика (Текущая / Макс)** | `39.23%` / `39.23%` (Пик: `$39.29`) | Стоп-кран при просадке 40% |
| **Закрытых сделок / Win Rate** | `244` / `64.3%` | Brier Score: `0.2280` |

## 📂 Открытые позиции (0 / 8)
*Нет активных позиций.*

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
| Will ADO Den Haag win on 2026-12-06? | Sports | YES | `87.2%` | `3.4%` | `+83.8 п.п.` | `3.28%` | REJECTED: Contract price $0.034 outside sweet spot [$0.70, $0.92] |
| Will ADO Den Haag vs. SBV Excelsior end in a draw? | Sports | NO | `70.5%` | `2.6%` | `+67.9 п.п.` | `1.11%` | REJECTED: Contract price $0.026 outside sweet spot [$0.70, $0.92] |
| Will ADO Den Haag win on 2026-12-06? | Sports | YES | `87.2%` | `1.7%` | `+85.5 п.п.` | `1.00%` | REJECTED: Contract price $0.017 outside sweet spot [$0.70, $0.92] |
| Will ADO Den Haag vs. SBV Excelsior end in a draw? | Sports | NO | `71.3%` | `2.5%` | `+68.8 п.п.` | `0.51%` | REJECTED: Contract price $0.025 outside sweet spot [$0.70, $0.92] |
| Will ADO Den Haag win on 2026-12-06? | Sports | YES | `87.2%` | `2.6%` | `+84.6 п.п.` | `1.53%` | REJECTED: Contract price $0.026 outside sweet spot [$0.70, $0.92] |
| Will ADO Den Haag vs. SBV Excelsior end in a draw? | Sports | NO | `71.3%` | `3.2%` | `+68.1 п.п.` | `0.80%` | REJECTED: Contract price $0.032 outside sweet spot [$0.70, $0.92] |
