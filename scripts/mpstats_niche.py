"""
Анализ ниши/категории через Mpstats API (Wildberries).
Тянет сводку по категории за период и печатает ключевые цифры рынка.

Запуск:
    python scripts/mpstats_niche.py "Женщинам/Платья" 2026-05-01 2026-05-31

Авторизация — токен в заголовке X-Mpstats-TOKEN (см. .env).
API доступен только при оплаченной подписке Mpstats.
"""
import os
import sys

import requests
from dotenv import load_dotenv

load_dotenv()

BASE = "https://mpstats.io/api"
TOKEN = os.getenv("MPSTATS_TOKEN")


def category(path: str, date_from: str, date_to: str):
    if not TOKEN:
        sys.exit("Нет MPSTATS_TOKEN в .env. См. docs/02-get-tokens.md")
    args = dict(
        params={"path": path, "d1": date_from, "d2": date_to},
        headers={"X-Mpstats-TOKEN": TOKEN, "Content-Type": "application/json"},
        timeout=90,
    )
    try:
        resp = requests.post(f"{BASE}/wb/get/category", json={}, **args)
        if resp.status_code == 405:  # часть методов Mpstats — только GET
            resp = requests.get(f"{BASE}/wb/get/category", **args)
    except requests.RequestException:
        sys.exit("Не получилось связаться с Mpstats — проверьте интернет и повторите.")
    if resp.status_code == 401:
        sys.exit("401: токен Mpstats неверный, истёк или подписка не оплачена.")
    if resp.status_code == 429:
        retry = resp.headers.get("Retry-After", "?")
        sys.exit(f"429: превышен лимит тарифа. Повтор через {retry} сек.")
    if not resp.ok:
        sys.exit(f"Ошибка Mpstats ({resp.status_code}). Повторите позже.")
    return resp.json()


def summarize(data, path):
    items = data.get("data", data if isinstance(data, list) else [])
    print(f"Ниша: {path}")
    print(f"Товаров в выгрузке: {len(items)}")
    if not items:
        print("Пусто — проверьте путь категории и даты.")
        return
    revenue = sum(i.get("revenue", 0) for i in items)
    with_sales = sum(1 for i in items if i.get("sales", 0) > 0)
    print(f"Суммарная выручка ниши: {revenue:,.0f} ₽".replace(",", " "))
    print(f"Товаров с продажами: {with_sales} из {len(items)} "
          f"({with_sales / len(items) * 100:.0f}%)")
    top = sorted(items, key=lambda i: i.get("revenue", 0), reverse=True)[:10]
    print("\nТоп-10 по выручке:")
    for i in top:
        print(f"  {str(i.get('name', '—'))[:40]:<40} {i.get('revenue', 0):>12,.0f} ₽".replace(",", " "))


if __name__ == "__main__":
    if len(sys.argv) < 4:
        sys.exit('Использование: python scripts/mpstats_niche.py "Путь/Категории" YYYY-MM-DD YYYY-MM-DD')
    path = sys.argv[1]
    summarize(category(path, sys.argv[2], sys.argv[3]), path)
