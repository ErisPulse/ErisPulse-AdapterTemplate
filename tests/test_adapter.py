"""适配器骨架离线单元测试：不发起网络请求，不读取用户 config。"""

import importlib
from dataclasses import is_dataclass
from pathlib import Path

from ErisPulse import BaseAdapter, BaseConfig, BaseI18n, RequestDSL, SendDSL

import PlatformAdapter

try:
    import tomllib
except ModuleNotFoundError:
    import tomli as tomllib


def test_adapter_subclasses_base():
    assert issubclass(PlatformAdapter.PlatformAdapter, BaseAdapter)


def test_declarative_classes():
    assert is_dataclass(PlatformAdapter.PlatformAdapter.ConfigClass)
    assert issubclass(PlatformAdapter.PlatformAdapter.ConfigClass, BaseConfig)
    assert issubclass(PlatformAdapter.PlatformAdapter.I18nClass, BaseI18n)


def test_config_defaults():
    cfg = PlatformAdapter.PlatformAdapter.ConfigClass()
    assert cfg.api_endpoint == "https://api.example.com"
    assert cfg.mode == "server"
    assert cfg.token == ""
    assert cfg.request_timeout == 30


def test_i18n_keys_cover_five_languages():
    for name in ("api_endpoint", "mode", "token"):
        key = getattr(PlatformAdapter.PlatformAdapter.I18nClass, name)
        assert key.default
        for lang in ("zh-CN", "zh-TW", "en", "ja", "ru"):
            assert key.translations.get(lang), f"{name} 缺 {lang}"


def test_dsl_inner_classes():
    assert issubclass(PlatformAdapter.PlatformAdapter.Send, SendDSL)
    assert issubclass(PlatformAdapter.PlatformAdapter.Request, RequestDSL)
    assert issubclass(PlatformAdapter.PlatformAdapter.Api, BaseAdapter.Api)


def test_entry_point_declaration_resolves():
    root = Path(__file__).resolve().parents[1]
    with (root / "pyproject.toml").open("rb") as fh:
        data = tomllib.load(fh)
    eps = data["project"]["entry-points"]["erispulse.adapter"]
    assert eps["platform_adapter"] == "PlatformAdapter:PlatformAdapter"
    module_name, _, attr = eps["platform_adapter"].partition(":")
    mod = importlib.import_module(module_name)
    assert getattr(mod, attr) is PlatformAdapter.PlatformAdapter


def test_version_matches_pyproject():
    root = Path(__file__).resolve().parents[1]
    with (root / "pyproject.toml").open("rb") as fh:
        data = tomllib.load(fh)
    assert PlatformAdapter.__version__ == data["project"]["version"]
