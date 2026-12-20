---
title: 模块开发（进阶）
order: 11
tab_group: module-development
tab_label: 进阶
---

# 模块开发（进阶）

本文说明引用回复与抢答、正则匹配、定时推送、Hook、平台事件以及完善模块包的常用工具。基础入门流程参见[模块开发](module-development.md)。

## 进阶多轮对话

以下示例沿用基础页的导入（`Bot`、`I18NContext` 与 `WaitCancelException`）。

### 引用回复（<CommandInline command="greet apply" />）

`wait_reply()` 要求用户引用机器人的提示消息回复。平台不支持引用回复时，框架会自动转为等待下一条消息，传入 `all_=True` 可允许任意成员回复。

示例：

```python
@greet.command("apply {{I18N:greet.help.apply}}")
async def _(msg: Bot.MessageSession):
    try:
        reply = await msg.wait_reply(
            I18NContext("greet.message.apply.prompt"),
            timeout=120,
        )
    except WaitCancelException:
        await msg.finish(I18NContext("greet.message.timeout"))
        return
    note = reply.as_display(text_only=True).strip()
    await msg.finish(I18NContext("greet.message.apply.done", note=note))
```

### 任意成员抢答（<CommandInline command="greet quiz" />）

若允许场景内任意成员参与抢答或接龙，可使用 `wait_anyone()`。

示例：

```python
@greet.command("quiz {{I18N:greet.help.quiz}}")
async def _(msg: Bot.MessageSession):
    try:
        reply = await msg.wait_anyone(
            I18NContext("greet.message.quiz.prompt"),
            timeout=30,
        )
    except WaitCancelException:
        await msg.finish(I18NContext("greet.message.quiz.timeout"))
        return
    answer = reply.as_display(text_only=True).strip()
    await msg.finish(I18NContext("greet.message.quiz.result", answer=answer))
```

<ChatExample
  :messages="[
    { role: 'user', text: '~greet quiz' },
    { role: 'bot', text: '抢答开始！30 秒内任意成员发送任意问候词即可接龙。', hint: { label: '任意成员', kind: 'detail', text: '`wait_anyone()` 收集场景内任意成员的下一条非命令消息，`wait_reply()` 在平台不支持引用回复时也会自动回退。' } },
    { role: 'user', text: '早安！' },
    { role: 'bot', text: '收到接龙内容：“早安！”，本轮抢答结束！' },
  ]"
/>

## 自动触发

### 正则匹配

需要直接按文本模式匹配消息并触发时，请使用 `@greet.regex()`，同时在 `module()` 中声明 `regex=True`。

示例：

```python
import re

from akaribot.core.api import Bot, I18NContext, PlainElement


# mode="M" 从开头匹配，msg.matched_msg 为 Match 对象
@greet.regex(r"签到\s*(\d+)", mode="M", element_filter=(PlainElement,))
async def _(msg: Bot.MessageSession):
    count = int(msg.matched_msg.group(1))
    await msg.finish(I18NContext("greet.message.sign", count=count))


# mode="A" 全文查找全部匹配并去重，msg.matched_msg 为匹配元组
@greet.regex(
    r"#([A-Za-z0-9_\u4e00-\u9fff]+)",
    flags=re.I,
    mode="A",
    desc="{I18N:greet.help.regex.tag}",
    element_filter=(PlainElement,),
)
async def _(msg: Bot.MessageSession):
    tags = "、".join(msg.matched_msg[:5])
    await msg.send_message(I18NContext("greet.message.tags", tags=tags))
```

<ChatExample
  :messages="[
    { role: 'user', text: '签到 7', hint: { label: '开头匹配', kind: 'detail', text: '`mode` 为 `M` 时从消息开头匹配，`msg.matched_msg` 为 `Match` 对象。' } },
    { role: 'bot', text: '已记录第 7 次问候签到！' },
    { role: 'user', text: '今天打卡 #早起 #学习', hint: { label: '全文去重', kind: 'detail', text: '`mode` 为 `A` 时全文查找全部匹配并去重，`msg.matched_msg` 为匹配元组。' } },
    { role: 'bot', text: '已为你记录话题标签：早起、学习' },
  ]"
/>

常用选项如下：

- `element_filter=(PlainElement,)`：仅匹配纯文本元素。
- `trigger_once_startup=True`：每个场景在实例启动后仅触发一次。
- `skip_long_message_confirm=True`：跳过超长消息确认。 <DocHint label="性能提示" kind="tip" text="正则回调在每条消息到达时均可能被检查，处理逻辑应保持简短，避免耗时操作。" />

### 定时推送

后台定时任务没有会话上下文，需要主动向已启用 `greet` 的场景推送消息时，请调用 `Bot.post_message()`。

示例：

```python
from akaribot.core.api import Bot, CronTrigger, I18NContext, IntervalTrigger


@greet.schedule(CronTrigger.from_crontab("0 4 * * *"))
async def clean_cache():
    for path in greet.cache_path("tmp").glob("*.tmp"):
        path.unlink(missing_ok=True)


@greet.schedule(IntervalTrigger(minutes=30))
async def refresh():
    ...


@greet.schedule(CronTrigger.from_crontab("0 9 * * MON"))
async def weekly_report():
    await Bot.post_message("greet", I18NContext("greet.message.weekly"))
```

周一上午 9 点，所有启用了 `greet` 模块的场景会自动收到主动推送。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~module enable greet' },
    { role: 'bot', key: 'core.message.module.enable.success', params: { module: 'greet' } },
    { role: 'divider', text: '周一 09:00', hint: { label: '触发器', kind: 'detail', text: '由 `CronTrigger` 触发。\n`IntervalTrigger` 会按 `schedule_interval_multiplier` 倍数调整间隔。' } },
    { role: 'bot', text: '新的一周开始啦，早安各位！发送 `~greet` 开始今天的问候吧。', hint: { label: '主动推送', kind: 'detail', text: '定时任务无会话上下文，通过 `Bot.post_message()` 向启用了该模块的场景推送。' } },
  ]"
/>

`@greet.schedule()` 支持 `CronTrigger`、`IntervalTrigger`、`DateTrigger` 以及 `AndTrigger`、`OrTrigger` 组合触发器。 <DocHint label="叠加装饰器" kind="tip" text="同一函数可叠加多个 `@schedule` 装饰器。" /> <DocHint label="间隔缩放" kind="detail" text="`IntervalTrigger` 按 `schedule_interval_multiplier` 倍数调整触发间隔，便于测试时缩短周期。" />

## 扩展事件流

### 挂载 Hook

Hook 挂载在消息处理流程的固定阶段，用于统计、出站拦截或统一异常处理。

示例：

```python
from akaribot.core.api import Bot, HookPoint, I18NContext, Logger


# 1. 命令执行完成后记录日志
@greet.hook(point=HookPoint.EXECUTION_FINISHED, priority=50, name="count")
async def _(ctx: Bot.ParserHookContext):
    if ctx.module_name != "greet":
        return
    Logger.info(f"greet 执行完成: {ctx.command_first_word}")


# 2. 拦截出站消息（返回 ctx.Stop() 取消发送，或改写 ctx.outgoing.chain）
@greet.hook(point=HookPoint.OUTGOING_BEFORE_SEND, priority=10, name="mute_guard")
async def _(ctx: Bot.ParserHookContext):
    if ctx.session_info.fetch and ctx.session_info.muted:
        return ctx.Stop()


# 3. 统一处理已知异常（返回 ctx.Handled() 阻止默认错误日志）
@greet.hook(point=HookPoint.EXECUTION_ERROR, priority=90, name="friendly_error", timeout=0)
async def _(ctx: Bot.ParserHookContext):
    if ctx.module_name != "greet":
        return
    error = ctx.data.get("error")
    if not isinstance(error, Exception):
        return
    Logger.error(f"greet 执行失败: {error!r}")
    await ctx.msg.send_message(I18NContext("greet.message.error"))
    return ctx.Handled()
```

说明：

- `priority` 数值越小越先执行（默认 `100`），`timeout` 默认 5 秒。 <DocHint label="超时控制" kind="detail" text="`timeout` 小于或等于 0 表示不限制执行时间。" /> <DocHint label="作用域" kind="detail" text="`server_scope=True` 的 Hook 不受场景模块开关限制，但仍受全局停用与平台范围限制。" />
- 带名称的 Hook 按 `<模块名称>.<钩子名称>` 注册，通过 `Bot.Hook.trigger()` 触发。 <DocHint label="调用范围" kind="detail" text="传入 `greet.count` 仅调用对应回调，传入模块名称 `greet` 时按优先级执行该模块全部带名称的 Hook。" />

### 订阅平台事件

`@greet.event()` 用于订阅适配器上报的平台事件，例如在新成员入群时记录日志或发送欢迎语。使用该装饰器前，需要在 `module()` 中声明 `event=True`。

示例：

```python
from akaribot.core.api import Bot, Logger


@greet.event("member_joined", available_for="QQBot|Group")
async def _(event: Bot.EventInfo):
    Logger.info(f"新成员加入: {event.target_id}, {event.sender_id}")
```

将事件目标转换为会话对象并发送欢迎消息后，群聊中的效果如下。

示例：

<ChatExample
  :messages="[
    { role: 'divider', text: '新成员加入了群聊', hint: { label: '事件过滤', kind: 'rule', text: '订阅平台事件需要在 `module()` 中声明 `event=True`，并通过 `available_for` 限定平台范围。' } },
    { role: 'bot', text: '欢迎新朋友加入！发送 `~greet` 可以打个招呼哦。' },
  ]"
/>

### `HookPoint` 阶段速查

核心解析器当前提供 <DocMetric name="core.hook_points" /> 个阶段入口，按消息从进入系统到发回平台的顺序排列如下：

<FactList source="core.hook_points" />

## 完善模块包

### 完整包结构

当 `greet` 需要包含配置表与数据库时，完整目录结构如下：

```text
akari-bot-module-greet/
  pyproject.toml
  akaribot/modules/greet/
    __init__.py         module() 声明与命令/任务/Hook
    config.py           @on_module_config 配置模板（可选）
    database/models.py  DBModel 数据模型（可选）
    locales/zh_cn.json  文案与配置注释
    manifest.toml       包元数据清单
```

### 模块清单

`pyproject.toml` 声明依赖与入口点，`manifest.toml` 声明包元数据（实际版本范围以包根目录 `pyproject.toml` 为准）。

示例：

```toml
# pyproject.toml
dependencies = ["akari-bot-core"]

[project.entry-points."akaribot.modules"]
greet = "akaribot.modules.greet"

# manifest.toml
schema = 1
requires_core_api = ">=1,<2"
config_table = "module_greet"
provides_modules = ["greet"]
```

`manifest.toml` 常用字段如下：

| 字段 | 说明 |
| --- | --- |
| `schema` | 清单结构版本，当前为 `1` |
| `requires_core_api` | 核心 API 兼容区间，默认 `>=1,<2` |
| `locales` | 语言文件目录，默认 `locales`，相对导入包目录解析 |
| `assets` | 只读静态资源目录，未设置时使用导入包根目录 |
| `migrations`、`config_migrations` | 数据库迁移与配置迁移目录 |
| `config_table`、`config_schema_version` | 配置表名与新配置初始结构版本（默认 `1`） |
| `provides_modules` | 该包提供的模块名称列表 |
| `owned_tables` | 数据清理时属于该包的数据表列表 |
| `credential_fields` | 启动前用于检查多实例重复的登录信息字段 |

模块代码仅需从 `akaribot.core.api` 导入所需公开接口。包的依赖排序、热重载与失败排查细节，参见[架构](architecture.md)。

### 按需接入进阶能力

当模块需要权限控制、独立配置、数据表或多语言文案时，可按需查阅对应专题文档：

| 需求 | 常见做法 | 详细指南 |
| --- | --- | --- |
| 限制调用权限 | 在 `module()` 或 `@command()` 中声明权限门槛，或在运行时调用 `msg.check_permission()` 动态判断 | [权限](permissions.md) |
| 提供模块配置 | 在 `config.py` 中使用 `@on_module_config("greet")` 声明配置表，并在 `locales/zh_cn.json` 补充字段注释 | [配置](config.md) |
| 持久化业务数据 | 在 `database/models.py` 中继承 `DBModel` 定义数据表，并在 `manifest.toml` 的 `owned_tables` 中声明 | [数据库](database.md) |
| 管理多语言文案 | 所有用户可见回复使用 `I18NContext("key", **参数)`，统一维护在 `locales/zh_cn.json` | [本地化](i18n.md) |

### 常用业务工具

核心框架内置了冷却、花瓣积分与小游戏状态 3 个高频工具，可直接在命令中调用。例如，为 <CommandInline command="greet" /> 添加 30 秒冷却：

```python
from akaribot.core.api import Bot, CoolDown, I18NContext


@greet.command("daily {{I18N:greet.help.daily}}")
async def _(msg: Bot.MessageSession):
    remaining = CoolDown("greet_daily", msg, delay=30).check()
    if remaining:
        await msg.finish(I18NContext("greet.message.cooldown", seconds=int(remaining)))
        return
    await msg.finish(I18NContext("greet.message.daily_ok"))
```

3 个常用工具的适用场景与入口如下：

| 工具 | 适用场景 | 常用入口 |
| --- | --- | --- |
| `CoolDown` | 按用户或整个场景限制触发频率 | `CoolDown(key, msg, delay, whole_target=False)`、`CoolDown.for_command(command, msg, default=0.0)`（优先读取场景命令级冷却覆盖），`check()` 返回剩余秒数 |
| 花瓣工具 | 查询、签到获取或增减用户的花瓣余额并发送提示 | `gained_petal()`、`lost_petal()`、`cost_petal()`、`sign_get_petal()`、`reset_petals_if_due()` |
| `PlayState` | 按会话保存小游戏的运行状态（默认 3600 秒过期） <DocHint label="保留键" kind="limit" text="`PlayState.update()` 禁止覆盖 `_status`、`_generation` 与 `_session`。" /> | `PlayState(game, msg)`，`running()` 标记运行中，`disable()` 取消等待中的交互 |

### 管理运行时资源

若模块需要保存跨重载的内存状态、管理缓存目录或启动后台协程，请优先使用模块对象提供的资源管理接口（`greet.*`）。这些资源由框架在重载与退出时统一清理，常用方法如下：

| 方法 | 用途 |
| --- | --- |
| `greet.state()` | 保存跨热重载不丢失的进程内状态 |
| `greet.cache()` | 创建随模块版本变化自动失效的缓存 |
| `greet.resource()` | 延迟加载外部资源，并在模块卸载或退出时自动释放 |
| `greet.cache_path()` | 获取框架管理的模块缓存目录 |
| `greet.cleanup()` | 注册模块退出时的清理回调 |
| `greet.spawn()` | 启动由框架跟踪生命周期的后台异步任务 |

此外，同一用户已有命令正在执行时，框架会自动拒绝并发发起的新命令并提示稍后再试。 <DocHint label="锁租约" kind="limit" text="执行锁租约最长保持 15 分钟，超时后自动回收，防止异常中断导致锁无法释放。" /> <DocHint label="并行命令" kind="tip" text="无需互斥的命令可在 `@command()` 中声明 `parallel=True`。" />

## 相关文档

- `akaribot.core.api` 全部公开符号清单，参见[公开 API](public-api.md)。
- 模块在 Server 内的加载与执行流程，参见[架构](architecture.md)。
