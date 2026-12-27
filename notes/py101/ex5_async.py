"""W1-5 · 练习 5：async / await（约 45 分钟）

和 Java 最大的不同：asyncio 是单线程事件循环。
  - 只有执行到 await 的地方才会切换协程；一段没有 await 的代码天然是原子的
  - 千万别在 async 函数里调 time.sleep() / requests.get()：会把整个事件循环卡死
  - asyncio.gather 并发跑多个协程，返回顺序与传入顺序一致
  - 超时用 asyncio.wait_for(coro, timeout=...)，或 async with asyncio.timeout(...)（3.11+）

完成标准：pytest notes/py101/test_ex5_async.py -q 全绿
"""

import asyncio
from collections.abc import Awaitable, Callable


async def fetch_all(fetcher: Callable[[str], Awaitable[int]], urls: list[str]) -> list[int]:
    """并发调用 fetcher(url)，返回结果列表，顺序与 urls 一致。

    fetcher 是一个 async 函数，例如 `async def fetch(url: str) -> int`。
    必须是并发（测试会量并发峰值），不能一个 await 完再 await 下一个。
    空列表返回 []。
    """
    raise NotImplementedError


async def wait_with_timeout(seconds: float, timeout: float) -> bool:
    """等 seconds 秒：timeout 秒内等完返回 True；超时返回 False（且不要再等下去）。"""
    raise NotImplementedError


class AsyncCounter:
    """协程安全的计数器。

    incr(n) 要做「读-改-写」，中间要 `await asyncio.sleep(0)` 模拟真实的异步 IO 空档，
    所以必须用 asyncio.Lock 保护临界区，否则 100 个并发 incr() 会丢更新。
    测试会断言：10 个协程各 incr 10 次之后 value == 100。
    """

    def __init__(self) -> None:
        self.value = 0
        # TODO: 在这里建锁

    async def incr(self, n: int = 1) -> None:
        raise NotImplementedError
