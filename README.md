# Bulgarian Labor-Market Lead-Generation Pipeline

## English

This repository provides the initial scaffolding for a lead-generation pipeline targeting the Bulgarian labor market, focusing on shortage occupations.

### Pipeline Stages

1. **Ingestion**: Fetch raw open data from the National Employment Agency (Агенция по заетостта) sources at az.government.bg and related open data portals (data.egov.bg).
2. **Filtering**: Basic cleaning and selection of relevant records.
3. **Enrichment**: Add scoring based on occupation shortages and geographic proximity to vacancy clusters.
4. **Verification**: Human-in-the-loop confirmation step (simulated via Viber in production).
5. **Packaging**: Store scored candidates and leads in SQLite for packaging and sale.

## Български

Това хранилище предоставя първоначалната структура за тръбопровод за генериране на лидове, насочен към българския пазар на труда, с фокус върху дефицитни професии.

### Етапи на тръбопровода

1. **Поемане на данни (Ingestion)**: Извличане на сурови отворени данни от източници на Агенция по заетостта (az.government.bg) и свързани портали за отворени данни.
2. **Филтриране (Filtering)**: Основно почистване и подбор на релевантни записи.
3. **Обогатяване (Enrichment)**: Добавяне на оценка въз основа на дефицитни професии и географска близост до клъстери от свободни места.
4. **Верификация (Verification)**: Стъпка за потвърждение от човек (симулирана чрез Viber в производство).
5. **Опаковане (Packaging)**: Съхранение на оценени кандидати и лидове в SQLite за опаковане и продажба.

---

**Note / Забележка:** This is scaffolding and structure only. Do not install packages or run against live data without review.
