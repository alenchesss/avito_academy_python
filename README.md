## Итоговый проект
### Анализ данных о лауретах Нобелевской премии

### Источник данных

Данные загружаются через [Nobel Prize API](https://api.nobelprize.org/2.1/laureates?limit=1200) в формате JSON. Для загрузки данных необходимо подключение к интернету.

### Структура проекта

Проект выполнен на Python 3.10.4.
- `laureates_countries_task.ipynb` - подготовка и анализ данных, визуализация и выводы
- `json_dict_processing.py` - обработка вложенных словарей по конфигурации
- `laureates_configs.py` - конфиги обработки данных о лауреатах
- `prizes_configs.py` - конфиг обработки данных о премиях
- `dataset_helpers.py` - проверка пропусков, фильтрация, группировка и агрегация данных
- `aggregations.py` - функции агрегации
- `atribute_manager.py` - добавление вычисляемых атрибутов
- `text_vectorizers.py` - классы для анализа текстов
- `stopwords.py` - список стоп-слов
- `test_*.py` - тесты модулей
- `requirements.txt` - зависимости

### 1. Установка зависимостей

Из корневой папки проекта создайте виртуальное окружение и активируйте его (Windows PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Установите зависимости:

```bash
python -m pip install -r requirements.txt
```

### 2. Запуск проекта

Запустите Jupyter Notebook:

`jupyter notebook`

Откройте файл `laureates_countries_task.ipynb`.

Выполните все ячейки последовательно через
Kernel → Restart & Run All.

### 3. Запуск тестов

```bash
python -m pytest -v
```

Для просмотра покрытия кода тестами:

```bash
python -m pytest --cov=aggregations --cov=atribute_manager --cov=dataset_helpers --cov=json_dict_processing --cov=laureates_configs --cov=prizes_configs --cov=text_vectorizers --cov-report=term-missing
```