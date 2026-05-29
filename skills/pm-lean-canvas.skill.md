---
name: pm-lean-canvas
description: Заполняет Lean Canvas — 9 блоков бизнес-гипотез на одной странице. По Ash Maurya. Честно показывает где данные, где допущения. Используй при старте нового продукта, стресс-тесте стратегии, выравнивании команды. Триггеры: "lean canvas", "лин канвас", "бизнес-модель", "9 блоков", "канвас продукта", "описать бизнес на одной странице", "проверить стратегию", "канвас для продукта"
---

# Lean Canvas

Одностраничная бизнес-гипотеза. Делает допущения о проблеме, клиенте, решении и монетизации явными и проверяемыми. Каждый блок честно помечается: Validated / Assumed / Low confidence.

## Когда использовать

- Старт нового продукта или фичи — зафиксировать тезис
- Стресс-тест существующей стратегии
- Сравнение двух стратегических вариантов
- Выравнивание команды перед началом работ
- Reality check в середине разработки

## Когда НЕ использовать

- Нужна глубина по одному блоку → использовать `/pm-jtbd-canvas`, `/pm-problem-statement`, `/pm-user-personas`
- Пишешь PRD или user stories → не тот инструмент
- Устоявшийся бизнес с известными клиентами → лучше Business Model Canvas

## Инструкция — порядок заполнения (важен)

1. **Problem** — топ-3 проблемы по интенсивности и частоте. + Existing Alternatives: что клиент делает сейчас (включая non-consumption).
2. **Customer Segments** — кто имеет эти проблемы острее всего. Отдельно: Early Adopters — самые болезненные, достижимые, готовые пробовать.
3. **Unique Value Proposition** — одно предложение с проверяемым обещанием. + High-Level Concept ("X для Y").
4. **Solution** — топ-3 фичи для топ-3 проблем (1:1 маппинг).
5. **Channels** — Compounding (контент, SEO, сообщество) vs Traction (платный трафик, outbound).
6. **Revenue Streams** — модель, цена, объём, LTV, математика.
7. **Cost Structure** — CAC, fixed vs variable, cost driver.
8. **Key Metrics** — 3-5 leading indicators (AARRR).
9. **Unfair Advantage** — что нельзя легко скопировать. Если пусто — честно пометить как открытый вопрос.

## Формат вывода

```
LEAN CANVAS: [Название продукта/кампании]
Создан: [дата] | Режим: content | Уверенность: [общая]

1. PROBLEM [confidence: High/Med/Low]
Проблема 1: [с обоснованием]
Проблема 2:
Проблема 3:
Existing Alternatives: [что делают сейчас, включая "ничего"]

2. CUSTOMER SEGMENTS [confidence: ]
Широкий сегмент: [описание]
Early Adopters: [кто купит первым и почему]

3. UNIQUE VALUE PROPOSITION [confidence: ]
UVP: [одно предложение]
High-Level Concept: "[X для Y]"

4. SOLUTION [confidence: ]
→ Для проблемы 1: [решение]
→ Для проблемы 2: [решение]
→ Для проблемы 3: [решение]

5. CHANNELS [confidence: ]
Compounding: [органика, контент]
Traction: [платный трафик, прямые продажи]

6. REVENUE STREAMS [confidence: ]
Модель: [subscription/transaction/etc]
Цена: [X ₽]
Объём: [N покупок/мес]
Math: [расчёт MRR]

7. COST STRUCTURE [confidence: ]
CAC: [стоимость привлечения]
Fixed: [постоянные расходы]
Variable: [переменные]
Cost driver: [что масштабируется линейно]

8. KEY METRICS [confidence: ]
Acquisition: [метрика]
Activation: [метрика]
Retention: [метрика]
Revenue: [метрика]
Referral: [метрика]
North Star: [одна главная метрика]

9. UNFAIR ADVANTAGE [confidence: ]
[Что нельзя скопировать / открытый вопрос]

EVIDENCE & CONFIDENCE
Validated (реальные данные): [список]
Assumed (гипотезы): [список]
Open Questions (нужно проверить): [список]
```
