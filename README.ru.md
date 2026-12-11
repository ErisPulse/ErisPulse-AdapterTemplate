[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse-AdapterTemplate" />

# ErisPulse-AdapterTemplate

**Шаблон адаптера ErisPulse — регистрация адаптера платформы через entry-point `erispulse.adapter`.**

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/official.svg" alt="ErisPulse Official">
</p>

</div>

---

Каркас адаптера платформы [ErisPulse](https://github.com/ErisPulse/ErisPulse). Подкласс `BaseAdapter` отвечает за конфигурацию, жизненный цикл и стандартные действия; подкласс `BaseConverter` преобразует события платформы в OneBot12. Группа entry-point `erispulse.adapter` регистрирует адаптер во фреймворке.

В комплекте: каркас адаптера, офлайн-модульные тесты и гейт lint + test + build.

## Использование шаблона

Создайте репозиторий из этого шаблона и переименуйте:

| Место | Значение шаблона | Заменить на |
|---|---|---|
| Каталог пакета / `name` в `pyproject.toml` | `PlatformAdapter` / `ErisPulse-PlatformAdapter` | `<Platform>Adapter` / имя вашего пакета |
| Имена классов | `PlatformAdapter` / `PlatformAdapterConverter` | ваши имена классов |
| Ключ и значение entry-point | `platform_adapter = "PlatformAdapter:PlatformAdapter"` | ваш ключ и путь к классу |
| `platform=` в `Converter.py` | `"platform"` | ваш идентификатор платформы |

Аналогичный каркас можно создать напрямую командой `epsdk create adapter -n MyAdapter` — клонировать шаблон не нужно.

## Структура

```
PlatformAdapter/
├── __init__.py        # экспорт + __version__
├── Core.py            # подкласс BaseAdapter: ConfigClass / I18nClass / Send / Request / Api / жизненный цикл
└── Converter.py       # события платформы → OneBot12
tests/
├── conftest.py        # collect_ignore = ["manual"]
├── test_adapter.py    # офлайн
└── test_converter.py  # офлайн
```

## Реализация

- `Core.py`: реализуйте `call_api` / `start` / `shutdown`; конфигурация объявляется в `ConfigClass`, ключи перевода — в `I18nClass` (вложенные классы, фреймворк регистрирует их автоматически).
- `Converter.py`: сопоставляйте нативные события в `convert`; `build_base_event` заполняет общие поля, данные платформы попадают в `{platform}_raw`.
- `Send.Raw_ob12` отправляет сегменты OneBot12; методы `Api` сопоставляют стандартные действия с `call_api`.

## Объявление entry-point

```toml
[project.entry-points."erispulse.adapter"]
telegram = "TelegramAdapter:TelegramAdapter"
```

Ключ — это аргумент `sdk.adapter.get()`.

## Использование

Через фасад sdk:

```python
adapter = sdk.adapter.get("platform_adapter")
info = await adapter.Api.get_user_info("123")
```

## Установка и проверки

```bash
pip install -e .
ruff check .
pytest -q
python -m build
```

Правила разработки: [AGENTS.md](AGENTS.md). Журнал изменений: [CHANGELOG.md](CHANGELOG.md). Полное руководство: `docs/zh-CN/developer-guide/adapters/` во фреймворке.

---

<div align="center">

**Related** · [ErisPulse](https://github.com/ErisPulse/ErisPulse) · [ModuleTemplate](https://github.com/ErisPulse/ErisPulse-ModuleTemplate) · [Документация](https://www.erisdev.com) · [Issues](https://github.com/ErisPulse/ErisPulse-AdapterTemplate/issues)

</div>