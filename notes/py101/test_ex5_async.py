"""W1-5 · 练习 5 的验收测试。不要改这个文件。"""

import asyncio
import time

from ex5_async import AsyncCounter, fetch_all, wait_with_timeout


async def test_fetch_all_preserves_order():
    async def fetcher(url: str) -> int:
        await asyncio.sleep(0.01 if url != "u3" else 0.0)
        return int(url[-1])

    assert await fetch_all(fetcher, ["u1", "u2", "u3"]) == [1, 2, 3]
    assert await fetch_all(fetcher, []) == []


async def test_fetch_all_is_concurrent():
    active = 0
    peak = 0

    async def fetcher(url: str) -> int:
        nonlocal active, peak
        active += 1
        peak = max(peak, active)
        await asyncio.sleep(0.05)
        active -= 1
        return 0

    await fetch_all(fetcher, ["a", "b", "c", "d"])
    assert peak == 4, f"并发峰值只有 {peak}，说明是串行 await（要 gather / TaskGroup）"


async def test_wait_with_timeout():
    assert await wait_with_timeout(0.0, 1.0) is True
    t0 = time.monotonic()
    assert await wait_with_timeout(1.0, 0.05) is False
    assert time.monotonic() - t0 < 0.5, "超时后必须马上返回，不能继续把 1 秒等完"


async def test_counter_is_coroutine_safe():
    c = AsyncCounter()

    async def worker() -> None:
        for _ in range(10):
            await c.incr()

    await asyncio.gather(*(worker() for _ in range(10)))
    assert c.value == 100, f"丢更新了：value={c.value}，锁没起作用"


async def test_counter_step():
    c = AsyncCounter()
    await asyncio.gather(c.incr(5), c.incr(3))
    assert c.value == 8
