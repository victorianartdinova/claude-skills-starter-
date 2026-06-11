"""
Рекламные кампании Wildberries (Promotion API) — ЧТЕНИЕ.
Показывает список кампаний и сводную статистику (показы, клики, CTR, расход).

Запуск:
    python scripts/wb_ads.py                                # список кампаний
    python scripts/wb_ads.py stats 2026-06-01 2026-06-10    # статистика за период

Скрипт пока только читает данные. Управление ставками/бюджетом/паузой помощник
делает по вашему запросу, дописывая код под конкретную задачу, — и сначала всегда
показывает план и ждёт подтверждения (см. CLAUDE.md).
"""
import os
import sys

import requests
from dotenv import load_dotenv

load_dotenv()

BASE = "https://advert-api.wildberries.ru"
TOKEN = os.getenv("WB_TOKEN_ADVERT")


def _headers():
    if not TOKEN:
        sys.exit("Нет WB_TOKEN_ADVERT в .env. См. docs/02-get-tokens.md")
    return {"Authorization": TOKEN}


def _check(resp):
    if resp.status_code == 401:
        sys.exit("401: токен рекламы неверный или без категории «Продвижение».")
    if resp.status_code == 429:
        sys.exit("429: слишком частые запросы, подождите минуту и повторите.")
    if not resp.ok:
        sys.exit(f"Ошибка Wildberries ({resp.status_code}). Повторите позже.")
    return resp


def _get(path, **params):
    try:
        resp = requests.get(f"{BASE}{path}", params=params or None,
                            headers=_headers(), timeout=90)
    except requests.RequestException:
        sys.exit("Не получилось связаться с Wildberries — проверьте интернет и повторите.")
    return _check(resp).json()


def list_campaigns():
    data = _get("/adv/v1/promotion/count")
    print(f"Всего кампаний: {data.get('all', 0)}")
    for group in data.get("adverts", []):
        print(f"  тип {group.get('type')}, статус {group.get('status')}: "
              f"{len(group.get('advert_list', []))} кампаний")
    return data


def fullstats(date_from: str, date_to: str):
    ids = [x for x in
           (a.get("advertId")
            for g in list_campaigns().get("adverts", [])
            for a in g.get("advert_list", []))
           if x]
    if not ids:
        print("Кампаний нет.")
        return
    # v3/fullstats c 2025 — метод GET, id через запятую, beginDate/endDate
    data = _get("/adv/v3/fullstats", ids=",".join(map(str, ids)),
                beginDate=date_from, endDate=date_to)
    print(f"\nСтатистика {date_from} → {date_to}:")
    for c in data:
        views, clicks, spend = c.get("views", 0), c.get("clicks", 0), c.get("sum", 0)
        ctr = (clicks / views * 100) if views else 0
        print(f"  кампания {c.get('advertId')}: показы {views}, клики {clicks}, "
              f"CTR {ctr:.2f}%, расход {spend:,.0f} ₽".replace(",", " "))


if __name__ == "__main__":
    if len(sys.argv) >= 4 and sys.argv[1] == "stats":
        fullstats(sys.argv[2], sys.argv[3])
    else:
        list_campaigns()
