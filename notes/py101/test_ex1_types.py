"""W1-4 · 练习 1 的验收测试。不要改这个文件。"""

import pytest

from ex1_types import MissingUserId, normalize_user_id, parse_retry_after, summarize_status


def test_user_id_top_level_stripped():
    assert normalize_user_id({"user_id": "  u-1 "}) == "u-1"


def test_user_id_nested_account():
    assert normalize_user_id({"account": {"user_id": 1001}}) == "1001"


def test_user_id_nested_profile():
    assert normalize_user_id({"profile": {"user_id": "p-9"}}) == "p-9"


def test_user_id_precedence_and_blank():
    rec = {"user_id": "   ", "account": {"user_id": "a-1"}, "profile": {"user_id": "p-1"}}
    assert normalize_user_id(rec) == "a-1"


def test_user_id_zero_is_valid():
    assert normalize_user_id({"user_id": 0}) == "0"


def test_user_id_skips_bad_nested_values():
    rec = {"account": None, "profile": "not-a-dict"}
    with pytest.raises(MissingUserId):
        normalize_user_id(rec)


def test_user_id_missing_raises():
    with pytest.raises(MissingUserId):
        normalize_user_id({"account": {"user_id": "  "}})


def test_retry_after_values():
    assert parse_retry_after("1.5") == 1.5
    assert parse_retry_after("2") == 2.0
    assert parse_retry_after(" 3 ") == 3.0
    assert parse_retry_after(None) == 0.0
    assert parse_retry_after("") == 0.0
    assert parse_retry_after("-1") == 0.0
    assert parse_retry_after("Wed, 21 Oct 2026 07:28:00 GMT") == 0.0


def test_summarize_status():
    got = summarize_status([200, 200, 404, 500, 302])
    assert got == {"2xx": 2, "3xx": 1, "4xx": 1, "5xx": 1, "other": 0}
    assert summarize_status([]) == {"2xx": 0, "3xx": 0, "4xx": 0, "5xx": 0, "other": 0}
    assert summarize_status([99, 600])["other"] == 2
