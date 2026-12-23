# Data Sources / Източници на данни

## English

The primary source is the National Employment Agency of Bulgaria (Агенция по заетостта), official website: https://www.az.government.bg/

Related open datasets (vacancies, job seekers statistics, temporary employment providers, program results, etc.) are published on Bulgaria's national open data portal:
https://data.egov.bg (organization: Агенция по заетостта)

Typical formats are CSV (often with Bulgarian text requiring UTF-8 or cp1251 encoding).

The accompanying `sample_fetch.py` demonstrates downloading one raw sample dataset, auto-detecting encoding (UTF-8 preferred, then cp1251), and printing field names plus the first five rows. Replace the placeholder URL with a real resource download link from the portal.

## Български

Основният източник е Агенция по заетостта, официален сайт: https://www.az.government.bg/

Свързани отворени набори от данни (свободни места, статистика за търсещи работа, предприятия за временна заетост, резултати от програми и др.) се публикуват на националния портал за отворени данни:
https://data.egov.bg (организация: Агенция по заетостта)

Типични формати са CSV (често с български текст, изискващ UTF-8 или cp1251 кодировка).

Скриптът `sample_fetch.py` демонстрира изтегляне на един суров примерен набор, авто-откриване на кодировката (UTF-8 предпочитано, след това cp1251) и отпечатване на имената на полетата плюс първите пет реда. Заменете placeholder URL с реален линк за изтегляне от портала.
