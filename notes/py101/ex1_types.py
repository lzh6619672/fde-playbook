"""W1-4 · 练习 1：类型标注（约 15 分钟）

要点
  - 每个函数都写全类型标注：参数 + 返回值。FDE 的集成代码靠标注自解释。
  - dict[str, Any] 里的 Any 表示「结构不确定」——上游数据就是脏的，这是故意的。
  - 只实现函数体；不要改函数名 / 参数名 / 返回值类型，不要改测试文件。

完成标准：pytest notes/py101/test_ex1_types.py -q 全绿
"""

from typing import Any


class MissingUserId(Exception):
    """记录里拿不到 user_id 时抛出。"""


def normalize_user_id(record: dict[str, Any]) -> str:
    """从一条异构记录里取 user_id，规整成字符串。

    取值顺序：record["user_id"] → record["account"]["user_id"] → record["profile"]["user_id"]
    规则：
      - 取第一个「存在、不是 None、转成字符串后 strip 不为空」的值
      - 返回其 strip 后的字符串（int 也能转：1001 -> "1001"）
      - account / profile 可能不存在，也可能是 None 或不是 dict，不能因此崩掉
      - 三处都取不到 → raise MissingUserId("user_id not found")
    注意：0 是合法值。别用 `if value:` 判空，0 会被当成假。
    """
    raise NotImplementedError


def parse_retry_after(header: str | None) -> float:
    """把 429 响应头 Retry-After 的值解析成秒数（float）。

      - "1.5" -> 1.5，"2" -> 2.0，首尾空白忽略
      - None / "" / 纯空白 -> 0.0
      - 负数 -> 0.0
      - 不是数字（如 HTTP-date "Wed, 21 Oct 2026 07:28:00 GMT"）-> 0.0
    """
    raise NotImplementedError


def summarize_status(codes: list[int]) -> dict[str, int]:
    """统计一组 HTTP 状态码。

    返回固定五个 key："2xx" "3xx" "4xx" "5xx" "other"，没有的填 0，不得缺 key。
      - 200 <= c < 300 归 "2xx"，300-399 "3xx"，400-499 "4xx"，500-599 "5xx"，其余归 "other"
      - 例：[200, 200, 404, 500, 302] -> {"2xx": 2, "3xx": 1, "4xx": 1, "5xx": 1, "other": 0}
    """
    raise NotImplementedError
