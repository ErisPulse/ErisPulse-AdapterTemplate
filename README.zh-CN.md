[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse-AdapterTemplate" />

# ErisPulse-AdapterTemplate

**ErisPulse 适配器模板——经 `erispulse.adapter` 入口点注册平台适配器。**

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/official.svg" alt="ErisPulse Official">
</p>

</div>

---

[ErisPulse](https://github.com/ErisPulse/ErisPulse) 平台适配器的脚手架。`BaseAdapter` 子类承担配置、生命周期与标准动作；`BaseConverter` 子类把平台事件转换为 OneBot12。入口点组 `erispulse.adapter` 将适配器注册进框架。

自带适配器骨架、离线单元测试与 lint + test + build 门禁。

## 使用模板

用本模板创建你的仓库，然后改名：

| 位置 | 模板值 | 改成 |
|---|---|---|
| 包目录 / `pyproject.toml` 的 `name` | `PlatformAdapter` / `ErisPulse-PlatformAdapter` | `<Platform>Adapter` / 你的包名 |
| 类名 | `PlatformAdapter` / `PlatformAdapterConverter` | 你的类名 |
| entry-point 键与值 | `platform_adapter = "PlatformAdapter:PlatformAdapter"` | 你的键与类路径 |
| `Converter.py` 的 `platform=` | `"platform"` | 你的平台标识 |

也可直接用 `epsdk create adapter -n MyAdapter` 生成同类骨架，无需克隆本模板。

## 结构

```
PlatformAdapter/
├── __init__.py        # 导出 + __version__
├── Core.py            # BaseAdapter 子类：ConfigClass / I18nClass / Send / Request / Api / 生命周期
└── Converter.py       # 平台事件 → OneBot12
tests/
├── conftest.py        # collect_ignore = ["manual"]
├── test_adapter.py    # 离线
└── test_converter.py  # 离线
```

## 实现

- `Core.py`：实现 `call_api` / `start` / `shutdown`；配置在 `ConfigClass`、翻译键在 `I18nClass` 中以嵌套类声明，框架自动注册。
- `Converter.py`：在 `convert` 中映射原生事件；`build_base_event` 填充公共字段，平台特有数据进 `{platform}_raw`。
- `Send.Raw_ob12` 发送 OneBot12 消息段；`Api` 方法把标准动作映射到 `call_api`。

## 声明入口点

```toml
[project.entry-points."erispulse.adapter"]
telegram = "TelegramAdapter:TelegramAdapter"
```

键名即 `sdk.adapter.get()` 的参数。

## 用法

走 sdk 门面：

```python
adapter = sdk.adapter.get("platform_adapter")
info = await adapter.Api.get_user_info("123")
```

## 安装与检查

```bash
pip install -e .
ruff check .
pytest -q
python -m build
```

开发规则见 [AGENTS.md](AGENTS.md)。更新日志见 [CHANGELOG.md](CHANGELOG.md)。完整指南见框架 `docs/zh-CN/developer-guide/adapters/`。

---

<div align="center">

**Related** · [ErisPulse](https://github.com/ErisPulse/ErisPulse) · [ModuleTemplate](https://github.com/ErisPulse/ErisPulse-ModuleTemplate) · [文档](https://www.erisdev.com) · [Issues](https://github.com/ErisPulse/ErisPulse-AdapterTemplate/issues)

</div>