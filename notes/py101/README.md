# 今日 · W1-4 + W1-5：Python 校准

> 日期：2026-12-27（周日）。今天 2 个块，约 4 小时。
> 今日目标：不看文档能写出 async 函数、pydantic 模型、pytest 用例。

## 0. 环境（已就绪，不用重装）

| 项 | 值 |
|---|---|
| 解释器 | Python 3.12.10（`.venv/`） |
| 依赖 | httpx 0.29.0 / pydantic 2.14.4 / pytest 9.2.0 / pytest-asyncio 1.5.0 / PyYAML 6.0.5 |
| 仓库根 | `C:\Users\lihua\WorkBuddy\2026-12-27-11-01-09\outputs\fde-playbook` |

**Git Bash**
```bash
cd /c/Users/lihua/WorkBuddy/2026-12-27-11-01-09/outputs/fde-playbook
source .venv/Scripts/activate
python -m pytest notes/py101/test_ex1_types.py -q
```
**PowerShell 7**
```powershell
cd C:\Users\lihua\WorkBuddy\2026-12-27-11-01-09\outputs\fde-playbook
.venv\Scripts\Activate.ps1
python -m pytest notes\py101\test_ex1_types.py -q
```

## 1. 今天按顺序做（每个 ex = 一个文件里填函数体）

| # | 文件 | 练什么 | 时长 | 过关命令（在仓库根执行） |
|---|---|---|---|---|
| 1 | `ex1_types.py` | 类型标注、脏数据取值、状态码统计 | 15 min | `python -m pytest notes/py101/test_ex1_types.py -q` |
| 2 | `ex2_models.py` | pydantic v2：校验、extra、默认值 | 30 min | `python -m pytest notes/py101/test_ex2_models.py -q` |
| 3 | `ex3_comprehensions.py` | 推导式、Counter、defaultdict | 20 min | `python -m pytest notes/py101/test_ex3_comprehensions.py -q` |
| 4 | `ex4_errors.py` | 自定义异常、`raise ... from e` | 20 min | `python -m pytest notes/py101/test_ex4_errors.py -q` |
| — | 做完 ex1-4 → **叫阿策 review** | | | |
| 5 | `ex5_async.py` | `gather`、超时、`asyncio.Lock` | 45 min | `python -m pytest notes/py101/test_ex5_async.py -q` |
| 6 | `ex6_async_ctx.py` | `@asynccontextmanager`、`async with` | 25 min | `python -m pytest notes/py101/test_ex6_async_ctx.py -q` |

全部跑：`python -m pytest notes/py101 -q`（做完前会有 41 个失败，正常）。

## 2. Java → Python 对照（先扫一眼，做完再回来看）

| Java 里你熟的 | Python 对应 | 关键差异 |
|---|---|---|
| `List<String>` / `Map<String,Object>` | `list[str]` / `dict[str, Any]` | 内置泛型，跑起来不擦除，不用 import |
| `Optional<T>` + `if (x == null)` | `T \| None` + `if x is None` | **别写 `if not x`**：0 / "" / [] 都会被当假 |
| Lombok `@Data` / record | `@dataclass` / pydantic `BaseModel` | dataclass 无校验；pydantic 构造即校验 |
| Bean Validation + Jackson | pydantic v2 | `model_validate(dict)` / `model_validate_json(str)` / `model_dump(mode="json")` |
| `catch (E e) { throw new X(e); }` | `raise X(...) from e` | 不带 `from` 会丢 `__cause__`，排障断链 |
| `CompletableFuture.allOf` | `asyncio.gather` | **单线程事件循环**；只有 await 处才切换 |
| `synchronized` / `ReentrantLock` | `asyncio.Lock` | 没有 await 的代码段天然原子，也天然不会被打断 |
| try-with-resources | `with` / `async with` | 协议方法 `__aenter__` / `__aexit__`；`@asynccontextmanager` 是生成器写法 |
| `Executors.newFixedThreadPool` | `asyncio.create_task` + Semaphore | Task 要留引用，否则可能被 GC 吞掉异常 |

## 3. 今天刻意埋的 7 个坑（踩到了才算学过）

1. **真值判断**：`if value:` 把 `0` 当空。ex1 的 `{"user_id": 0}` 会抓出来。
2. **pydantic 默认放行未知字段**：多传一个字段不报错，脏数据就这么进来的。ex2 要 `extra="forbid"`。
3. **可变默认值共享**：`tags: list[str] = []` 所有实例共用一个 list（Python 的函数默认参数是定义时求值一次）。ex2 要 `Field(default_factory=list)`。
4. **pydantic v2 换了名字**：v1 的 `.dict()` / `.parse_obj()` / `class Config` 在 v2 是 `.model_dump()` / `.model_validate()` / `model_config = ConfigDict(...)`。网上旧教程很多，认准 v2。
5. **异常链**：忘写 `from e`，`__cause__` 就是 `None`，面试官问“根因是什么”你答不上来。ex4 验收这条。
6. **在 async 里写串行 await**：`for u in urls: await fetcher(u)` 语法没错、结果也对，但完全没有并发。ex5 量并发峰值。
7. **Lock 只在有 await 的临界区里才有意义**：`incr` 中间有 `await asyncio.sleep(0)`，没有锁就会丢更新。

## 4. 每题做完，合上电脑自问（答不出＝这题没过）

- **ex1**：为什么用 `record.get("k")` 而不是 `record["k"]`？`record.get("k", "default")` 区分得了「键不存在」和「值是 None」吗？
- **ex2**：`model_validate` 和直接 `Ticket(**d)` 有什么区别？`ValidationError` 怎么打印出逐字段信息？
- **ex3**：`{**d}` / 字典推导里重复 key 是谁覆盖谁？`set` 为什么不能放 `dict`？
- **ex4**：`raise X from e` 和 `raise X` 在 `__cause__` / `__context__` 上差在哪？`except OSError` 能不能接住 `FileNotFoundError`？
- **ex5**：`asyncio.gather` 里一个协程抛异常，其余协程会怎样？`asyncio.sleep(0)` 和 `time.sleep(0)` 的区别？
- **ex6**：`async with` 块里抛异常时，`@asynccontextmanager` 的 `finally` 还执行吗？`__aexit__` 返回 `True` 意味着什么？

## 5. 规则

- **卡住 20 分钟**：把完整报错贴给阿策，别硬扛，也别静默耗超过 30 分钟。
- **不要改 `test_*.py`**：测试是验收标准，改测试等于改考卷。
- **不要让我写整个文件**：可以问「这个报错什么意思」「这段为什么错」，代码自己敲。
- 做完一个 ex 就 commit 一次：
  ```bash
  git add -A && git commit -m "w01/py101: ex1 types"
  ```
