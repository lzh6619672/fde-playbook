"""W1-4 · 练习 2：pydantic v2 模型（约 30 分钟）

pydantic ≈ Jackson + Bean Validation 的合体：
  - 构造即校验：Ticket(...) 或 Ticket.model_validate(dict) 走同一套校验
  - 校验失败抛 ValidationError，e.errors() 能逐字段给出原因
  - 未知字段默认「静默忽略」—— 这对集成是危险的，要显式 forbid

在这里定义 Ticket，让它满足下面 5 条（测试逐条验收）：
  1. 字段
       id: str            非空（至少 1 个字符）
       title: str         自动去首尾空白；去完不能为空
       priority: Literal["low", "normal", "high"]   默认 "normal"
       tags: list[str]    默认空列表（不许共享同一个 list 实例）
       requester: str | None   默认 None
       created_at: datetime    传 ISO 字符串（"...+08:00" 或 "...Z"）能解析
  2. 未知字段一律拒收（extra="forbid"）
  3. 全局开启 str_strip_whitespace=True（这样 title 的空格是自动去的）
  4. model_dump(mode="json") 时 datetime 变回 ISO 字符串
  5. 把 priority 字段的默认值、tags 的「不共享」用对

提示：from pydantic import BaseModel, ConfigDict, Field
完成标准：pytest notes/py101/test_ex2_models.py -q 全绿
"""

from datetime import datetime
from typing import Literal

from pydantic import BaseModel

# TODO: 把下面的空壳换成完整模型
class Ticket(BaseModel):
    pass
