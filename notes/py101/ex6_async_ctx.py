"""W1-5 · 练习 6：async with 与 async 上下文管理器（约 25 分钟）

Java 的 try-with-resources 在 Python 里是 with / async with。
协议：同步是 __enter__ / __exit__，异步是 __aenter__ / __aexit__。
@asynccontextmanager 可以把一个 async 生成器函数直接变成 async with 可用的东西——
生成器里 yield 之前是「进入」，yield 之后（通常放 finally）是「退出」。

完成标准：pytest notes/py101/test_ex6_async_ctx.py -q 全绿
"""

from contextlib import asynccontextmanager


class FakeConn:
    """工具类，不要改。"""

    def __init__(self) -> None:
        self.closed = False

    async def ping(self) -> str:
        if self.closed:
            raise RuntimeError("connection is closed")
        return "pong"


@asynccontextmanager
async def open_conn():
    """进入时产生一个 FakeConn；退出时（无论正常结束还是块内抛异常）必须把它 closed 置 True。

    要求用 @asynccontextmanager 的写法：
        conn = FakeConn()
        try:
            yield conn
        finally:
            conn.closed = True
    """
    raise NotImplementedError
