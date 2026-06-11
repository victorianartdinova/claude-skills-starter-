"""
Продажи и заказы из Wildberries (Statistics API).
Тянет продажи с указанной даты и печатает короткую сводку.

Запуск:
    python scripts/wb_sales.py            # с начала текущей недели
    python scripts/wb_sales.py 2026-06-01 # с конкретной даты

Помощник (Claude) обычно запускает этот скрипт сам и разбирает вывод.
"""
import os
import sys
from datetime import date, timedelta

import requests
from dotenv import load_dotenv

load_dotenv()

BASE = "https://statistics-api.wildberries.ru"
TOKEN = os.getenv("WB_TOKEN_STATS")


def get_sales(date_from: str):
    if not TOKEN:
        sys.exit("Нет WB_TOKEN_STATS в .env. См. docs/02-get-tokens.md")
    try:
        resp = requests.get(
            f"{BASE}/api/v1/supplier/sales",
            params={"dateFrom": date_from},
            headers={"Authorization": TOKEN},
            timeout=60,
        )
    except requests.RequestException:
        sys.exit("Не получилось связаться с Wildberries — проверьте интернет и повторите.")
    if resp.status_code == 401:
        sys.exit("401: токен неверный или без категории «Статистика».")
    if resp.status_code == 429:
        sys.exit("429: слишком частые запросы, подождите минуту и повторите.")
    if not resp.ok:
        sys.exit(f"Ошибка Wildberries ({resp.status_code}). Повторите позже.")
    return resp.json()


def summarize(rows):
    total = sum(r.get("forPay", 0) for r in rows)
    by_sa = {}
    for r in rows:
        sa = r.get("supplierArticle", "—")
        by_sa[sa] = by_sa.get(sa, 0) + r.get("forPay", 0)
    top = sorted(by_sa.items(), key=lambda x: x[1], reverse=True)[:10]
    print(f"Продаж в выгрузке: {len(rows)}")
    print(f"К перечислению (forPay), итого: {total:,.0f} ₽".replace(",", " "))
    print("\nТоп-10 артикулов по выручке:")
    for sa, s in top:
        print(f"  {sa:<25} {s:>12,.0f} ₽".replace(",", " "))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        df = sys.argv[1]
    else:
        today = date.today()
        df = (today - timedelta(days=today.weekday())).isoformat()
    print(f"Продажи WB с {df}\n")
    summarize(get_sales(df))
