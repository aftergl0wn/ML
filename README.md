
### Как запустить проект:

Клонировать репозиторий и перейти в него в командной строке:

```
git clone https://github.com/aftergl0wn/ML.git
```

```
cd ML
```

Установить uv (macOS / Linux):

```
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Установить uv (Windows):

```
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Запуск скрипта:

```
uv run data.py
```

### Для информации:
Добавить новые зависимости можно через:

```
uv add
```

Проверить оформление кода:

```
uv run ruff check
```

Автоматически исправить ошибки:

```
uv run ruff check --fix
```

Отформатировать код:

```
uv run ruff format
```

