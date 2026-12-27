"""W1-4 · 练习 4 的验收测试。不要改这个文件。"""

import json

import pytest

from ex4_errors import AppError, ConfigError, load_config, parse_config


def test_exception_hierarchy():
    assert issubclass(ConfigError, AppError)


def test_parse_config_ok():
    assert parse_config('{"a": 1}') == {"a": 1}


def test_parse_config_invalid_json_chains_cause():
    with pytest.raises(ConfigError) as ei:
        parse_config("{not json")
    assert isinstance(ei.value.__cause__, json.JSONDecodeError)
    assert "invalid json" in str(ei.value)


@pytest.mark.parametrize("payload", ["[1,2]", "123", '"x"', "null"])
def test_parse_config_non_object(payload):
    with pytest.raises(ConfigError) as ei:
        parse_config(payload)
    assert "config must be a JSON object" in str(ei.value)


def test_load_config_ok(tmp_path):
    p = tmp_path / "app.yaml.json"
    p.write_text('{"name": "school"}', encoding="utf-8")
    assert load_config(p) == {"name": "school"}


def test_load_config_missing_chains_cause(tmp_path):
    p = tmp_path / "nope.json"
    with pytest.raises(ConfigError) as ei:
        load_config(p)
    assert isinstance(ei.value.__cause__, FileNotFoundError)
    assert "config not found" in str(ei.value)
    assert str(p) in str(ei.value)


def test_load_config_bad_json_keeps_single_layer(tmp_path):
    p = tmp_path / "bad.json"
    p.write_text("{oops", encoding="utf-8")
    with pytest.raises(ConfigError) as ei:
        load_config(p)
    assert isinstance(ei.value.__cause__, json.JSONDecodeError)
