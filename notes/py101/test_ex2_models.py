"""W1-4 · 练习 2 的验收测试。不要改这个文件。"""

from datetime import datetime, timedelta, timezone

import pytest
from pydantic import ValidationError

from ex2_models import Ticket

VALID = {
    "id": "T-1",
    "title": "  投影仪不亮  ",
    "created_at": "2026-12-27T10:00:00+08:00",
}


def test_defaults_and_strip():
    t = Ticket.model_validate(VALID)
    assert t.title == "投影仪不亮"
    assert t.priority == "normal"
    assert t.tags == []
    assert t.requester is None
    assert isinstance(t.created_at, datetime)
    assert t.created_at.utcoffset() == timedelta(hours=8)
    assert t.created_at.hour == 10


def test_unknown_field_is_forbidden():
    with pytest.raises(ValidationError):
        Ticket.model_validate({**VALID, "unexpected": 1})


def test_bad_priority_rejected():
    with pytest.raises(ValidationError):
        Ticket.model_validate({**VALID, "priority": "urgent"})


def test_blank_title_rejected():
    with pytest.raises(ValidationError):
        Ticket.model_validate({**VALID, "title": "   "})


def test_empty_id_rejected():
    with pytest.raises(ValidationError):
        Ticket.model_validate({**VALID, "id": ""})


def test_int_id_rejected():
    with pytest.raises(ValidationError):
        Ticket.model_validate({**VALID, "id": 123})


def test_tags_not_shared_between_instances():
    a = Ticket.model_validate(VALID)
    b = Ticket.model_validate(VALID)
    a.tags.append("x")
    assert b.tags == []
    assert Ticket.model_validate(VALID).tags == []


def test_from_json_and_z_suffix():
    raw = '{"id": "T-2", "title": "灯坏了", "created_at": "2026-12-27T02:00:00Z", "tags": ["维修"]}'
    t = Ticket.model_validate_json(raw)
    assert t.tags == ["维修"]
    assert t.created_at.utcoffset() == timedelta(0)


def test_dump_json_mode():
    t = Ticket.model_validate(VALID)
    d = t.model_dump(mode="json")
    assert isinstance(d["created_at"], str)
    assert d["priority"] == "normal"
    assert d["tags"] == []
