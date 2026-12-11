[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse-AdapterTemplate" />

# ErisPulse-AdapterTemplate

**ErisPulse 適配器模板——透過 `erispulse.adapter` 入口點註冊平台適配器。**

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/official.svg" alt="ErisPulse Official">
</p>

</div>

---

[ErisPulse](https://github.com/ErisPulse/ErisPulse) 平台適配器的腳手架。`BaseAdapter` 子類別承擔設定、生命週期與標準動作；`BaseConverter` 子類別把平台事件轉換為 OneBot12。入口點群組 `erispulse.adapter` 將適配器註冊進框架。

自帶適配器骨架、離線單元測試與 lint + test + build 門禁。

## 使用模板

用本模板建立你的倉庫，然後改名：

| 位置 | 模板值 | 改成 |
|---|---|---|
| 套件目錄 / `pyproject.toml` 的 `name` | `PlatformAdapter` / `ErisPulse-PlatformAdapter` | `<Platform>Adapter` / 你的套件名 |
| 類別名 | `PlatformAdapter` / `PlatformAdapterConverter` | 你的類別名 |
| entry-point 鍵與值 | `platform_adapter = "PlatformAdapter:PlatformAdapter"` | 你的鍵與類別路徑 |
| `Converter.py` 的 `platform=` | `"platform"` | 你的平台識別 |

也可直接用 `epsdk create adapter -n MyAdapter` 產生同類骨架，無需複製本模板。

## 結構

```
PlatformAdapter/
├── __init__.py        # 匯出 + __version__
├── Core.py            # BaseAdapter 子類別：ConfigClass / I18nClass / Send / Request / Api / 生命週期
└── Converter.py       # 平台事件 → OneBot12
tests/
├── conftest.py        # collect_ignore = ["manual"]
├── test_adapter.py    # 離線
└── test_converter.py  # 離線
```

## 實作

- `Core.py`：實作 `call_api` / `start` / `shutdown`；設定在 `ConfigClass`、翻譯鍵在 `I18nClass` 中以巢狀類別宣告，框架自動註冊。
- `Converter.py`：在 `convert` 中對映原生事件；`build_base_event` 填充公共欄位，平台特有資料進 `{platform}_raw`。
- `Send.Raw_ob12` 發送 OneBot12 訊息段；`Api` 方法把標準動作對映到 `call_api`。

## 宣告入口點

```toml
[project.entry-points."erispulse.adapter"]
telegram = "TelegramAdapter:TelegramAdapter"
```

鍵名即 `sdk.adapter.get()` 的參數。

## 用法

走 sdk 門面：

```python
adapter = sdk.adapter.get("platform_adapter")
info = await adapter.Api.get_user_info("123")
```

## 安裝與檢查

```bash
pip install -e .
ruff check .
pytest -q
python -m build
```

開發規則見 [AGENTS.md](AGENTS.md)。更新日誌見 [CHANGELOG.md](CHANGELOG.md)。完整指南見框架 `docs/zh-CN/developer-guide/adapters/`。

---

<div align="center">

**Related** · [ErisPulse](https://github.com/ErisPulse/ErisPulse) · [ModuleTemplate](https://github.com/ErisPulse/ErisPulse-ModuleTemplate) · [文件](https://www.erisdev.com) · [Issues](https://github.com/ErisPulse/ErisPulse-AdapterTemplate/issues)

</div>