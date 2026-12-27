"""W1-4 · 练习 3 的验收测试。不要改这个文件。"""

from ex3_comprehensions import (
    all_tags,
    duplicate_ids,
    group_by_priority,
    high_priority_ids,
    index_by_id,
)

TICKETS = [
    {"id": "T-1", "priority": "high", "tags": [" 维修", "灯光 "], "title": "投影仪不亮"},
    {"id": "T-2", "priority": "low", "tags": ["网络", ""], "title": "网速慢"},
    {"id": "T-3", "priority": "high", "tags": ["维修"], "title": "灯管闪烁"},
    {"id": "T-2", "priority": "normal", "tags": [], "title": "网速慢(重提)"},
]


def test_index_by_id_last_wins():
    idx = index_by_id(TICKETS)
    assert set(idx) == {"T-1", "T-2", "T-3"}
    assert idx["T-2"]["title"] == "网速慢(重提)"
    assert index_by_id([]) == {}


def test_high_priority_ids_in_order():
    assert high_priority_ids(TICKETS) == ["T-1", "T-3"]
    assert high_priority_ids([]) == []


def test_group_by_priority_all_keys_and_default_normal():
    g = group_by_priority(TICKETS)
    assert g == {"low": ["T-2"], "normal": ["T-2"], "high": ["T-1", "T-3"]}
    assert group_by_priority([]) == {"low": [], "normal": [], "high": []}
    assert group_by_priority([{"id": "X"}]) == {"low": [], "normal": ["X"], "high": []}
    assert group_by_priority([{"id": "Y", "priority": "weird"}])["normal"] == ["Y"]


def test_all_tags_stripped_and_deduped():
    assert all_tags(TICKETS) == {"维修", "灯光", "网络"}
    assert all_tags([]) == set()
    assert all_tags([{"id": "Z"}]) == set()


def test_duplicate_ids():
    assert duplicate_ids(TICKETS) == {"T-2"}
    assert duplicate_ids([{"id": "A"}, {"id": "B"}]) == set()
