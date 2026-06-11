# State Template

Шаблон для создания нового state файла продукта.

## Шаблон

```markdown
# Product State: {Название продукта}

product: {название}
slug: {slug}
started: {дата}
last_updated: {дата}

## Research
research_file: ""

## Описание
{2-3 предложения: что за продукт, для кого, какая проблема решается}

## Current Stage
{текущий этап: problem-statement | jtbd | personas | assumptions | opportunity-tree | lean-canvas | value-prop | ready}

## Artifacts
- problem-statement: pending | done
- jtbd: pending | done
- personas: pending | done
- assumptions: pending | done
- opportunity-tree: pending | done
- lean-canvas: pending | done
- value-prop: pending | done

## Context Notes
{ключевые факты о продукте которые нужно помнить между сессиями:
- целевой сегмент
- известные метрики (CPL, MRR, конверсии)
- ключевые ограничения
- важные решения уже принятые}

## Key Insights (заполняется по мере прохождения этапов)
{инсайты из артефактов которые влияют на следующие этапы}
```

## Правила обновления state

После каждого этапа обновить:
1. `last_updated` — сегодняшняя дата
2. `Artifacts` — изменить `pending` на `done` для завершённого этапа
3. `Current Stage` — следующий этап по порядку
4. `Key Insights` — добавить 1-2 ключевых инсайта из артефакта
