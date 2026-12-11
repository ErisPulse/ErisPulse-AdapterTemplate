[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse-AdapterTemplate" />

# ErisPulse-AdapterTemplate

**ErisPulse adapter template — register a platform adapter via the `erispulse.adapter` entry-point.**

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/official.svg" alt="ErisPulse Official">
</p>

</div>

---

Scaffold for an [ErisPulse](https://github.com/ErisPulse/ErisPulse) platform adapter. A `BaseAdapter` subclass handles configuration, lifecycle and standard actions; a `BaseConverter` subclass maps platform events to OneBot12. The `erispulse.adapter` entry-point registers the adapter with the framework.

Ships with the adapter skeleton, offline unit tests and a lint + test + build gate.

## Use this template

Create your repository from this template, then rename:

| Place | Template value | Change to |
|---|---|---|
| Package dir / `pyproject.toml` `name` | `PlatformAdapter` / `ErisPulse-PlatformAdapter` | `<Platform>Adapter` / your package name |
| Class names | `PlatformAdapter` / `PlatformAdapterConverter` | your class names |
| entry-point key and value | `platform_adapter = "PlatformAdapter:PlatformAdapter"` | your key and class path |
| `Converter.py` `platform=` | `"platform"` | your platform identifier |

Alternatively, `epsdk create adapter -n MyAdapter` generates the same skeleton directly — no need to clone this template.

## Structure

```
PlatformAdapter/
├── __init__.py        # exports + __version__
├── Core.py            # BaseAdapter subclass: ConfigClass / I18nClass / Send / Request / Api / lifecycle
└── Converter.py       # platform events → OneBot12
tests/
├── conftest.py        # collect_ignore = ["manual"]
├── test_adapter.py    # offline
└── test_converter.py  # offline
```

## Implement

- `Core.py`: implement `call_api` / `start` / `shutdown`; declare configuration in `ConfigClass` and translation keys in `I18nClass` (nested classes, auto-registered by the framework).
- `Converter.py`: map native events in `convert`; `build_base_event` fills the common fields, platform-specific data goes to `{platform}_raw`.
- `Send.Raw_ob12` sends OneBot12 segments; `Api` methods map standard actions to `call_api`.

## Declare the entry-point

```toml
[project.entry-points."erispulse.adapter"]
telegram = "TelegramAdapter:TelegramAdapter"
```

The key is the name passed to `sdk.adapter.get()`.

## Usage

Through the sdk facade:

```python
adapter = sdk.adapter.get("platform_adapter")
info = await adapter.Api.get_user_info("123")
```

## Install and checks

```bash
pip install -e .
ruff check .
pytest -q
python -m build
```

Development rules: [AGENTS.md](AGENTS.md). Changelog: [CHANGELOG.md](CHANGELOG.md). Full guide: framework `docs/zh-CN/developer-guide/adapters/`.

---

<div align="center">

**Related** · [ErisPulse](https://github.com/ErisPulse/ErisPulse) · [ModuleTemplate](https://github.com/ErisPulse/ErisPulse-ModuleTemplate) · [Documentation](https://www.erisdev.com) · [Issues](https://github.com/ErisPulse/ErisPulse-AdapterTemplate/issues)

</div>