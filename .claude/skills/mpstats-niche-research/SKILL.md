---
name: mpstats-niche-research
description: Use when the user wants market/niche/competitor analysis via Mpstats — category size, revenue, top products, competitor comparison, keyword/trend research, "анализ ниши / конкуренты / Mpstats / ёмкость рынка". Pulls market data from Mpstats API.
---

# Анализ ниши и конкурентов (Mpstats)

Когда пользователь исследует рынок: ёмкость ниши, конкурентов, что продаётся, тренды.
Это рыночные данные по всем продавцам (не только по своему кабинету).

## Что делать
1. Уточни нишу (путь категории, напр. «Женщинам/Платья») и период.
2. Запусти `python scripts/mpstats_niche.py "<Путь/Категории>" <дата-с> <дата-по>`.
3. Разбери: ёмкость ниши, доля товаров с продажами, топ по выручке, концентрация рынка.
4. Если пользователь сравнивает со своими товарами — сопоставь с данными из `wb-sales-report`.

## Важно
- Токен берётся из `MPSTATS_TOKEN` в `.env`. Авторизация — заголовок `X-Mpstats-TOKEN`.
- API Mpstats работает только при оплаченной подписке; лимиты зависят от тарифа.
- 429 — превышен лимит тарифа, в ответе есть `Retry-After` (сколько ждать).

## Как развивать этот навык
Mpstats отдаёт ещё товары, бренды, ключевые слова, поисковую выдачу. Добавь нужные
эндпоинты в `scripts/mpstats_niche.py` (база `https://mpstats.io/api/wb/...`) и опиши здесь.
