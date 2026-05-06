# YouTube Metrics CLI Report Tool

CLI-приложение для обработки CSV-файлов с метриками YouTube-видео и формирования отчетов по заданным правилам.

---

## 📌 Описание

Программа анализирует CSV-файлы с данными о видео и формирует отчет о **кликбейтных видео** — тех, у которых:

- CTR (click-through rate) > 15%
- retention_rate < 40%

Результат выводится в консоль в виде таблицы.

---

## 📊 Формат входных данных

CSV-файл должен содержать следующие колонки:
`title,ctr,retention_rate,views,likes,avg_watch_time`

Примеры:
```
Я бросил IT и стал фермером,18.2,35,45200,1240,4.2
Как я спал по 4 часа и ничего не понял,22.5,28,128700,3150,3.1
```

---

## 🚀 Запуск программы

### Установка зависимостей:

```bash
pip install -r requirements.txt
```

### Запуск:

```bash
python main.py --files examples/stats1.csv examples/stats2.csv --report clickbait
```

### Pytest:

```bash
pytest tests/test_clickbait.py
```

#### Если локальный venv:

```bash
$env:PYTHONPATH="."
pytest tests/test_clickbait.py
```

---

## ⚙️ Параметры
### `--files`

Список CSV-файлов для обработки.

Пример:

`--files data1.csv data2.csv`

### `--report`
 
Тип отчета.

На данный момент поддерживается:

- clickbait — отчет по кликбейтным видео

Пример:

`--report clickbait`

### `--export`
 
Название файла отчета для экспорта результата в формате CSV.

Пример:

`--export clickbait`