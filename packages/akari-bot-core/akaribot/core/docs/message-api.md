---
title: 消息 API
order: 20
tab_group: message-api
tab_label: 基础
---

# 消息 API

本文列出模块处理函数常用的会话对象、发送方法、等待交互与权限检查接口，所有符号均从 `akaribot.core.api` 导入。

## 高频操作速查

编写命令处理函数时，最常使用以下 3 类接口：

- **读取上下文**：通过 `msg.session_info` 获取平台、场景、发送者、语言、时区与平台能力标志。
- **发送回复**：调用 `await msg.send_message(...)` 发送中间结果，调用 `await msg.finish(...)` 发送最终结果并结束会话。
- **等待交互**：调用 `msg.wait_confirm()`、`msg.wait_next_message()`、`msg.wait_reply()` 或 `msg.wait_anyone()` 收集后续回复。

## 会话对象

模块处理函数接收 `Bot.MessageSession` 实例，用于访问当前会话快照与解析状态。常用字段与属性如下：

| 字段或属性 | 说明 |
| --- | --- |
| `session_info` | `SessionInfo` 快照，包含目标、发送者、平台能力、语言与权限 |
| `sent` / `trigger_msg` | 已发送消息链列表（默认为空列表） / 解析器处理后的触发文本 |
| `matched_msg` / `parsed_msg` | 正则或事件匹配结果 / 命令参数解析结果（无模板时可能为 `None`） |
| `t` / `t_str` / `target` | 按会话语言翻译键或文本 <DocHint label="已弃用" kind="limit" text="`target` 已弃用，等价于 `session_info`。" /> |

`msg.session_info` 常用字段如下：

| 字段 | 说明 |
| --- | --- |
| `target_id`、`target_from`、`client_name` | 场景 ID、平台来源与客户端名称 |
| `sender_id`、`sender_from`、`sender_name` | 发送者信息（主动推送会话中可能为空） |
| `message_id`、`reply_id`、`messages`、`session_id`、`timestamp` | 触发消息、引用目标、原始消息链、会话 UUID 与时间戳 |
| `prefixes`、`muted`、`custom_admins`、`enabled_modules` | 命令前缀、禁止发言状态、自定义管理员 Union ID 与已启用模块 |
| `locale`、`tz`、`display_tz`、`tz_label`、`display_tz_label` | `Locale` 对象（语言代码为 `locale.locale`）、场景时区与展示时区及其偏移文本 |
| `timezone_offset`、`display_timezone_offset`、`tmp` | 场景与个人显示时区偏移（`timedelta`，未设置时为 `None`）与临时字典 |
| `bot_name`、`bot_id`、`is_private`、`fetch`、`support_*` | 本地化机器人名称、账号 ID、私聊与主动会话标识及平台能力标志 |

## 发送消息

| 方法 | 关键参数（默认值） | 说明 |
| --- | --- | --- |
| `send_message()` | `message_chain`、`quote=True`、`disable_secret_check=False`、`callback=None`、`callback_id=None`、`callback_timeout=1800`、`callback_once=False` | 发送消息并返回 `FinishedSession` |
| `finish()` | 参数与 `send_message()` 相同，`message_chain` 可省略 | 发送后抛出 `SessionFinished`，未传入消息链时仅结束会话 |
| `send_direct_message()` | `message_chain`、`disable_secret_check=False` | 提交后立即返回 `None` |
| `send_private_message()` | `message_chain`、`user_id=None`、`disable_secret_check=False` | 私聊发送，返回消息 ID 列表（空列表表示失败） |

示例：

```python
from akaribot.core.api import Bot, I18NContext, Image, Plain


async def show(msg: Bot.MessageSession):
    sent = await msg.send_message([Plain("你好，"), Image("https://example.com/avatar.png")])
    if sent.message_id:
        await sent.delete()
    await msg.finish(I18NContext("demo.done"))
```

说明：

- `FinishedSession.message_id` 记录已发送的消息 ID 列表，调用 `await sent.delete()` 可撤回该消息。 <DocHint label="空列表" kind="detail" text="平台未返回消息 ID 时，`message_id` 为空列表。" />
- `callback` 在用户引用回复或点击交互按钮时触发，输入参数为响应的 `MessageSession`。 <DocHint label="回调期限" kind="detail" text="`callback_timeout` 默认 1800 秒，传入 `None` 时不限制有效时间，`callback_once=True` 表示仅触发一次。" /> <DocHint label="回调 ID" kind="detail" text="省略 `callback_id` 时，框架会为无 `reply_id` 的按钮生成虚拟 ID，无按钮时按实际消息 ID 绑定。" />

<NoticeBox type="warning">

发送路径默认执行 `MessageChain.is_safe` 的敏感信息扫描。检查未通过时，整条消息链会替换为 `error.message.chain.unsafe`。

仅当确认内容安全时，才允许传入 `disable_secret_check=True` 跳过检查。

</NoticeBox>

## 等待用户输入

| 方法 | 关键参数（默认值） | 说明 |
| --- | --- | --- |
| `wait_confirm()` | `message_chain=None`、`quote=True`、`delete=True`、`timeout=120`、`append_instruction=True`、`no_confirm_action=True`、`release_execution_lock=True`、`consume_any_message=False`、`confirm_token=None` | 等待确认，返回 `bool` |
| `wait_next_message()` | `message_chain=None`、`quote=True`、`delete=False`、`timeout=120`、`append_instruction=True` | 等待同一发送者的下一条消息，返回 `MessageSession` |
| `wait_reply()` | `message_chain`、`quote=True`、`delete=False`、`timeout=120`、`all_=False`、`append_instruction=True` | 等待引用该消息的回复，返回 `MessageSession` |
| `wait_anyone()` | `message_chain=None`、`quote=False`、`delete=False`、`timeout=120` | 等待场景内任意成员回复，返回 `MessageSession` |

示例：

```python
from akaribot.core.api import Bot, WaitCancelException


async def choose(msg: Bot.MessageSession):
    try:
        if not await msg.wait_confirm("确认继续吗？", timeout=60):
            await msg.finish("已取消")
    except WaitCancelException:
        await msg.finish("等待超时")
```

说明：

- **超时控制**：默认超时 120 秒，超时或取消时抛出 `WaitCancelException`。 <DocHint label="无限等待" kind="detail" text="传入 `None` 时不限制等待时间。" />
- **锁行为**：等待期间释放执行锁并在返回前重新获取，重新获取锁失败时抛出 `WaitCancelException`。
- **确认模式（`wait_confirm`）**：未传入 `confirm_token` 时接受常规确认词，传入时要求原样回复这个口令。 <DocHint label="全局开关" kind="detail" text="启用 `no_confirm` 返回 `no_confirm_action`。\n`consume_any_message=True` 时任意消息结束等待。" />
- **引用回复回退（`wait_reply`）**：平台不支持引用回复时，自动转为 `wait_next_message()`。 <DocHint label="回退参数" kind="detail" text="传入 `all_=True` 时转为 `wait_anyone()`，并以 `quote=False` 发送提示。" />
- **匹配消息处理**：`wait_confirm()` 与 `wait_reply()` 会直接取走匹配消息。 <DocHint label="解析穿透" kind="rule" text="`wait_next_message()` 与 `wait_anyone()` 收到的消息仍会经过常规解析器，命令消息不会结束等待。" />

<NoticeBox type="warning">

`WaitCancelException` 与 `SessionFinished` 均继承自 `BaseException`，无法通过 `except Exception` 捕获。

</NoticeBox>

## 权限检查

| 方法 | 类型 | 说明 |
| --- | --- | --- |
| `check_super_user()` | 同步 | 发送者是否为超级用户 |
| `check_permission()` | 异步 | 自定义管理员或超级用户返回 `True`，否则查询平台原生管理员权限 |
| `check_native_permission(user_id=None)` | 异步 | 查询指定成员或发送者的平台原生管理员权限 |

示例：

```python
from akaribot.core.api import Bot


async def manage(msg: Bot.MessageSession):
    if not msg.check_super_user() and not await msg.check_permission():
        await msg.finish("权限不足")
```

## 常用会话操作

| 方法 | 关键参数（默认值） | 说明 |
| --- | --- | --- |
| `as_display()` | `text_only=False`、`element_filter=None`、`connector="\n"` | 将触发消息转换为文本 <DocHint label="主动会话" kind="limit" text="`text_only=True` 仅保留纯文本。\n主动会话调用前需要检查 `messages` 是否为空。" /> |
| `delete()` | `reason=None` | 删除触发消息 |
| `sleep()` / `hold()` / `release()` / `start_typing()` / `end_typing()` | `s` / 无 | 暂停并释放执行锁 / 保持或释放平台上下文 / 切换输入状态 |
| `format_time()` / `format_num()` | `timestamp`、`date=True`、`simple=False`、`time=True`、`seconds=True`、`timezone=True` / `number`、`precision=0` | 按会话时区与语言格式化时间或格式化数值 |
| `now()` / `today()` | 无 | 按场景时区返回当前时间与日期 |
| `restrict_member()` / `unrestrict_member()` | `user_id`、`duration=None`、`reason=None`、`wait=False` | 禁止成员发言（`duration=None` 为永久）或解除禁止发言 |
| `kick_member()` / `ban_member()` / `unban_member()` | `user_id`、`reason=None`、`wait=False`（`kick_member` 支持 `wait`，`unban` 无 `reason`） | 移除、封禁或解除封禁成员 |
| `add_reaction()` / `remove_reaction()` | 表情参数 | 对触发消息添加或移除回应表情 |
| `grant_permission_group()` / `revoke_permission_group()` | 成员与权限组参数 | 管理平台权限组 |
| `call_onebot_api()` / `handle_error_signal()` | `api_name`、`**kwargs` / 错误信号参数 | 调用 OneBot 扩展接口或提交错误信号 <DocHint label="兼容说明" kind="limit" text="平台不支持时返回 `{'success': False, 'error': ...}`。\n旧接口 `call_api()` 已弃用。" /> |

## 进阶阅读

- 消息链运算、消息元素构造器、合并转发节点与平台自动回退规则，参见[消息 API（进阶）](message-api-advanced.md)。
- 模块注册与命令模板说明，参见[模块开发](module-development.md)。
