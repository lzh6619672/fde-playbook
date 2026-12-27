"""W1-4 · 练习 4：异常与异常链（约 20 分钟）

Java 的 `throw new Xxx(msg, cause)` 在 Python 里是 `raise Xxx(msg) from cause`。
要点：
  - 低层异常（json.JSONDecodeError、FileNotFoundError）不要直接漏给调用方，包成自己的异常
  - 包装时一律 `from e`，否则 __cause__ 是 None，traceback 断链，排障时看不到根因
  - 自定义异常继承一个根异常，调用方才能用一个 except 接住一整类

完成标准：pytest notes/py101/test_ex4_errors.py -q 全绿
"""

import json
from pathlib import Path
from typing import Any


class AppError(Exception):
    """所有业务异常的根。"""


class ConfigError(AppError):
    """配置读取 / 解析失败。"""


def parse_config(text: str) -> dict[str, Any]:
    """把 JSON 文本解析成 dict。

      - JSON 语法错误 → ConfigError("invalid json: <原始报错>")，且 __cause__ 必须是 json.JSONDecodeError
      - 顶层不是对象（如 "[1,2]"、"123"、'"x"'）→ ConfigError("config must be a JSON object")
      - 合法 → 返回 dict
    """
    raise NotImplementedError


def load_config(path: Path) -> dict[str, Any]:
    """读 UTF-8 文件并解析。

      - 文件不存在 → ConfigError(f"config not found: {path}")，且 __cause__ 必须是 FileNotFoundError
      - 其它读取失败（权限等）→ ConfigError(f"config unreadable: {path}")，保留 __cause__
      - 内容解析直接交给 parse_config：它抛的 ConfigError 原样透出（不要重复包装成两层）
    """
    raise NotImplementedError
