"""W1-5 · 练习 6 的验收测试。不要改这个文件。"""

import pytest

from ex6_async_ctx import FakeConn, open_conn


async def test_normal_exit_closes():
    async with open_conn() as conn:
        assert isinstance(conn, FakeConn)
        assert conn.closed is False
        assert await conn.ping() == "pong"
    assert conn.closed is True


async def test_exception_in_block_still_closes():
    seen = None
    with pytest.raises(ValueError):
        async with open_conn() as conn:
            seen = conn
            raise ValueError("boom")
    assert seen is not None
    assert seen.closed is True


async def test_ping_after_close_raises():
    async with open_conn() as conn:
        pass
    with pytest.raises(RuntimeError):
        await conn.ping()


async def test_each_open_gives_fresh_conn():
    async with open_conn() as a, open_conn() as b:
        assert a is not b
        assert a.closed is False and b.closed is False
    assert a.closed is True and b.closed is True


async def test_protocol_methods_exist():
    cm = open_conn()
    assert hasattr(cm, "__aenter__") and hasattr(cm, "__aexit__")
