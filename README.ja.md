[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse-AdapterTemplate" />

# ErisPulse-AdapterTemplate

**ErisPulse アダプターテンプレート — `erispulse.adapter` エントリーポイントでプラットフォームアダプターを登録。**

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/official.svg" alt="ErisPulse Official">
</p>

</div>

---

[ErisPulse](https://github.com/ErisPulse/ErisPulse) プラットフォームアダプターの scaffold。`BaseAdapter` サブクラスが設定・ライフサイクル・標準アクションを担当し、`BaseConverter` サブクラスがプラットフォームイベントを OneBot12 に変換する。エントリーポイントグループ `erispulse.adapter` がアダプターをフレームワークに登録する。

アダプターのスケルトン、オフラインユニットテスト、lint + test + build ゲートを同梱。

## テンプレートを使う

本テンプレートからリポジトリを作成し、名前を変更する：

| 箇所 | テンプレート値 | 変更先 |
|---|---|---|
| パッケージディレクトリ / `pyproject.toml` の `name` | `PlatformAdapter` / `ErisPulse-PlatformAdapter` | `<Platform>Adapter` / 自分のパッケージ名 |
| クラス名 | `PlatformAdapter` / `PlatformAdapterConverter` | 自分のクラス名 |
| entry-point のキーと値 | `platform_adapter = "PlatformAdapter:PlatformAdapter"` | 自分のキーとクラスパス |
| `Converter.py` の `platform=` | `"platform"` | 自分のプラットフォーム識別子 |

`epsdk create adapter -n MyAdapter` で同等のスケルトンを直接生成することもできます（このテンプレートのクローンは不要）。

## 構成

```
PlatformAdapter/
├── __init__.py        # エクスポート + __version__
├── Core.py            # BaseAdapter サブクラス：ConfigClass / I18nClass / Send / Request / Api / ライフサイクル
└── Converter.py       # プラットフォームイベント → OneBot12
tests/
├── conftest.py        # collect_ignore = ["manual"]
├── test_adapter.py    # オフライン
└── test_converter.py  # オフライン
```

## 実装

- `Core.py`：`call_api` / `start` / `shutdown` を実装する。設定は `ConfigClass`、翻訳キーは `I18nClass` にネストクラスとして宣言し、フレームワークが自動登録する。
- `Converter.py`：`convert` でネイティブイベントをマッピングする。`build_base_event` が共通フィールドを埋め、プラットフォーム固有データは `{platform}_raw` に入る。
- `Send.Raw_ob12` が OneBot12 メッセージセグメントを送信し、`Api` メソッドが標準アクションを `call_api` にマッピングする。

## エントリーポイントの宣言

```toml
[project.entry-points."erispulse.adapter"]
telegram = "TelegramAdapter:TelegramAdapter"
```

キー名が `sdk.adapter.get()` の引数になる。

## 使い方

sdk ファサード経由：

```python
adapter = sdk.adapter.get("platform_adapter")
info = await adapter.Api.get_user_info("123")
```

## インストールとチェック

```bash
pip install -e .
ruff check .
pytest -q
python -m build
```

開発ルールは [AGENTS.md](AGENTS.md)、変更履歴は [CHANGELOG.md](CHANGELOG.md)。完全なガイドはフレームワークの `docs/zh-CN/developer-guide/adapters/`。

---

<div align="center">

**Related** · [ErisPulse](https://github.com/ErisPulse/ErisPulse) · [ModuleTemplate](https://github.com/ErisPulse/ErisPulse-ModuleTemplate) · [ドキュメント](https://www.erisdev.com) · [Issues](https://github.com/ErisPulse/ErisPulse-AdapterTemplate/issues)

</div>