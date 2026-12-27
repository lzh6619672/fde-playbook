"""W1-4 · 练习 3：推导式与聚合（约 20 分钟）

一条工单长这样：
    {"id": "T-1", "title": "投影仪不亮", "priority": "high", "tags": ["维修", "灯光"]}

要求：每个函数都用推导式 / Counter / defaultdict 之类的单表达式写法完成，
不要写「新建列表 + for 循环 + append」的 Java 式代码（注释里写一句你的写法类型）。
字段缺失要能扛：tags 可能没有，priority 可能没有。

完成标准：pytest notes/py101/test_ex3_comprehensions.py -q 全绿
"""

from typing import Any


def index_by_id(tickets: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    """id -> 工单。重复 id 时后面的覆盖前面的。"""
    raise NotImplementedError


def high_priority_ids(tickets: list[dict[str, Any]]) -> list[str]:
    """priority == "high" 的 id，保持输入顺序。"""
    raise NotImplementedError


def group_by_priority(tickets: list[dict[str, Any]]) -> dict[str, list[str]]:
    """按 priority 分组，返回 {"low": [...], "normal": [...], "high": [...]}。

    三个 key 必须都在，没出现的 priority 给空列表。
    priority 缺失或不在三个值里的，归到 "normal"。
    """
    raise NotImplementedError


def all_tags(tickets: list[dict[str, Any]]) -> set[str]:
    """所有工单 tags 的并集：逐项 strip，丢掉空串。tags 字段可能缺失。"""
    raise NotImplementedError


def duplicate_ids(tickets: list[dict[str, Any]]) -> set[str]:
    """出现 2 次及以上的 id。"""
    raise NotImplementedError
