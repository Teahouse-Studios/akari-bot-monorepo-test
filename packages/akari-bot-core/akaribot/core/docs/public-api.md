# 公开 API

本文按功能分类整理 `akaribot.core.api` 与 `akaribot.core.api.adapters` 的主要公开接口。

若需要查看全部导出符号的完整签名与参数清单，参见自动生成的[完整 API 导出清单](api-reference.md)。

模块统一从 `akaribot.core.api` 导入所需符号，适配器额外导入 `akaribot.core.api.adapters`。

示例：

```python
from akaribot.core.api import Bot, I18NContext, MessageChain, Plain
```

## 快速导航

| 分类 | 核心符号 | 对应专题文档 |
| --- | --- | --- |
| 运行时入口 | `Bot` | [消息 API](message-api.md) |
| 会话对象 | `MessageSession`、`SessionInfo`、`FetchedMessageSession`、`FinishedSession` | [消息 API](message-api.md) |
| 消息链 | `MessageChain`、`I18NMessageChain`、`PlatformMessageChain`、`MessageNodes` | [消息 API](message-api.md) |
| 消息元素 | `Plain`、`Image`、`Button` 等内置元素与辅助函数 | [消息 API](message-api.md)、[占位符](placeholders.md) |
| 模块注册 | `module()`、`Bind.Module` | [模块开发](module-development.md) |
| 命令解析 | `CommandParser` | [模块开发](module-development.md) |
| 模块管理 | `ModulesManager`、`ModuleRuntimeManager` | [模块开发](module-development.md) |
| Hook 系统 | `HookPoint`、Hook 返回值 | [模块开发](module-development.md) |
| 配置接口 | `CFGManager`、配置模板 | [配置](config.md) |
| 数据库接口 | `DBModel`、Union 数据表 | [数据库](database.md) |
| 跨进程通信 | `ServerAPI`、`PlatformAPI`、`RpcError` | [JobQueue](queue.md) |
| 页面渲染 | `web_render`、图像辅助 | [WebRender](webrender.md) |
| 通用工具 | `Logger`、`Locale`、`CoolDown`、`TokenBucket`、HTTP、URL 审核 | [本地化](i18n.md) |
| 运维辅助 | `run_sys_command()`、`restart`、`send_email()` | [架构](architecture.md) |
| 适配器专用接口 | `ContextManager`、`Features`、`BotState`、`client_init()`、`S3Storage` | [适配器开发](adapter-development.md) |

## API 版本兼容

- `akaribot.core.api.__api_version__` 读取 `akaribot.core.registry.CORE_API_VERSION`，各成员包在 `manifest.toml` 的 `requires_core_api` 中声明兼容的核心 API 版本区间。
- 包注册前框架会校验兼容区间，版本超出区间时拒绝注册并记录原因。
- `__all__` 列出全部公开导出名称，新增导出时必须同步更新 `__all__` 与来源映射。 <DocHint label="延迟解析" kind="detail" text="未就绪的配置相关符号支持首次访问时延迟解析，确保 CLI 可以在配置加载前读取 `__api_version__`。" />

## 运行时入口

### `Bot`

`Bot` 是运行时主入口，负责保存全局状态、跨场景推送与会话获取：

- `Bot.MessageSession`：命令处理函数的参数类型，对应当前 `MessageSession` 实例。
- `Bot.post_message(module_name, message, session_list=None, **kwargs)`：向启用了指定模块的场景推送消息，同一通道仅投递一次，其余会话作为备用。
- `Bot.fetch_target(...)`：读取场景快照 `FetchedSessionInfo`，配合 `FetchedMessageSession.from_session_info()` 构造主动会话。
- `Bot.get_enabled_this_module(module_name)`：返回启用了指定模块的场景列表，常用于定时任务推送。
- `Bot.Hook.trigger(name, ...)`：触发通过 `@module.hook(name=...)` 注册的带名称的 Hook。

## 会话对象

### `MessageSession`

`MessageSession` 代表当前会话上下文，提供消息发送、等待交互、权限判断与执行锁管理（完整参数参见[消息 API](message-api.md)）：

- 发送与结束：`send_message()`（返回 `FinishedSession`）、`finish()`（发送后抛出 `SessionFinished`）、`delete()`。
- 交互等待：`wait_confirm()`、`wait_next_message()`、`wait_reply()`、`wait_anyone()`。等待期间释放执行锁，超时、取消或重新获取锁失败时抛出 `WaitCancelException`。
- 权限快照：`check_bot_state()` 返回 `BotState` 并写入 `SessionInfo.bot_state`。

### `SessionInfo`

可跨进程传输的会话快照，保存场景、发送者、客户端、语言、平台能力与机器人权限状态（字段表参见[消息 API](message-api.md#会话对象)）。

### `FetchedMessageSession`

由 `from_session_info()` 创建的主动会话，提供发送与等待方法，无原始触发消息。

### `FinishedSession`

`send_message()` 的返回对象，可调用 `delete()` 撤回刚发送的消息。

## 消息链

- `MessageChain`：核心消息链，提供 `create()`、`assign()`、`is_safe` 安全检查与 `to_str()` 序列化。
- `I18NMessageChain` / `PlatformMessageChain`：分别按会话语言或平台名称映射消息链，均要求包含 `default` 项。 <DocHint label="匹配顺序" kind="rule" text="发送时优先匹配平台消息链，其次匹配语言消息链。" />
- `MessageNodes`：组合合并转发节点。 <DocHint label="平台回退" kind="detail" text="目标平台不支持合并转发节点时，框架会自动将其渲染为图片。" />

## 消息元素

### 内置元素

便捷构造器用于快速创建消息元素，对应的真实类型名称为 `*Element`（基类为 `BaseElement`），详细参数参见[消息 API](message-api.md#消息元素)。按用途分类如下：

- **文本元素**：`Plain`、`Markdown`、`Embed`、`EmbedField`、`Url`、`Raw`。
- **媒体元素**：`Image`、`Audio`、`Video`。
- **交互元素**：`I18NContext`、`FormattedTime`、`Mention`、`ActionText`、`Button`、`ButtonFrame`。

### 辅助函数

- **按钮布局**：`ButtonPermission`、`ButtonRows`、`arrange_buttons()` 与 `build_button_rows()` 用于编排多行按钮。
- **消息链解析**：`get_message_chain()` 用于解析多平台与多语言消息链。
- **KE 码工具**：`match_kecode()` 与 `escape_special_char()` 用于处理 KE 码（富媒体消息占位符）的解析与转义。

## 模块注册

### `module()`

`module(name, ...)` 声明模块并返回 `Bind.Module`。

### `Bind.Module`

`Bind.Module` 提供以下常用装饰器：

- `command(template, ...)`：绑定命令模板与处理函数，支持 `Annotated[T, Choice()]` 选项类型标注与 `parallel=True` 并行执行。
- `regex(pattern, mode="M", ...)`：绑定正则（`mode="M"` 开头匹配，`mode="A"` 全文查找）。
- `schedule(trigger)`：绑定定时任务，支持 `CronTrigger`、`IntervalTrigger`、`DateTrigger`、`AndTrigger`、`OrTrigger`。
- `hook(point=..., priority=..., name=...)`：绑定 Hook，`priority` 数值越小，优先级越高。
- `event(event_name, ...)`：订阅平台事件，回调接收 `EventInfo`。

## 命令解析

### `CommandParser`

按命令模板解析输入，通过 `return_formatted_help_doc(locale=None)` 生成按权限过滤的帮助文本。

## 模块管理

### `ModulesManager`

管理模块注册、别名与依赖，提供 `load_module()`、`reload_module()` 与 `get_module_and_alias_first_words()`。

### `ModuleRuntimeManager`

通过 `get_or_create(module_name)` 管理 `ModuleRuntime`（`get()`、`get_state()`），状态模型为 `ModuleStatus`。

## Hook 系统

### `HookPoint`

定义消息处理流程中的各挂载点。

### Hook 返回值

Hook 回调可返回以下类型：

- `Handled`：声明已处理完毕。
- `Stop` 与 `StopScope`：按指定作用范围终止后续流程。
- `RecoveryProposal`：向调用方返回恢复建议。

## 配置接口

### `CFGManager`

`load()` 合并全局默认层与用户层，`get()` 按字段读取，`save()` 仅写回发生变更的用户配置。 <DocHint label="删除键" kind="rule" text="`delete()` 删除用户层键以回退至默认值。" /> <DocHint label="授权编辑" kind="rule" text="`edit_write()` 与 `edit_delete()` 仅用于明确授权的交互编辑场景。" />

### 配置模板

包括 `CoreConfig`、`BaseConfig`、`CoreSecretConfig`、`Secret`、`on_module_config()` 与 `on_bot_config()`。

## 数据库接口

### `DBModel`

模块数据表基类，提供 `get_by_target_id()` 与 `get_by_sender_id()` 查询。迁移脚本使用 `MigrationContext` 与 `fetch_module_db()`。

### Union 数据表

`SenderUnionInfo`、`TargetUnionInfo` 与绑定表 `SenderUnionBind`、`TargetUnionBind` 维护跨平台身份，跨表写入配合 `union_mutation()` 使用。

### 内置数据表

`StoredData`、`ModuleStatus`、`AnalyticsData` 与 `JobQueuesTable` 为核心内置数据表，`get_model_names()` 与 `get_model_fields()` 用于查看数据表结构。

## 跨进程通信

### `ServerAPI`

平台进程调用 Server 的 RPC 入口，涵盖消息与事件投递、触发 Hook、主动推送、异常上报与运行状态查询。

### `PlatformAPI`

Server 调用平台进程的 RPC 入口，涵盖收发消息、撤回、群组管理操作、权限查询、表情回应、输入状态与 OneBot 扩展调用。

### `RpcError`

RPC 异常基类，子类区分节点无法连接、超时、取消、方法不存在与协议错误（参见 [JobQueue](queue.md#rpc-调用)）。

## 页面渲染

### WebRender

`web_render` 负责网页截图，由 `init_web_render()`、`check_web_render_status()` 与 `close_web_render()` 管理生命周期。截图选项包括 `PageScreenshotOptions`（整页）、`SectionScreenshotOptions`（局部节点）、`SourceOptions`（源码）与 `RawOptions`（原始参数）。

### 图像辅助

`ImageTable` / `image_table_render()` 绘制表格图片，`msgchain2image()` 将消息链转换为图片，`svg_render()` 渲染 SVG。

## 通用工具

### 日志

`Logger` 提供分级日志输出，模块无需自行配置日志器。

### 本地化

`Locale.t()` 按键翻译，`Locale.t_str()` 替换字符串内嵌键，`lang_list` 列出支持的语言。

### 实例身份

`Info` 提供当前实例 ID（`Info.instance_id`）与带有实例后缀的客户端名称解析（`Info.resolve_client_name()`）。

### 频率限制

`CoolDown` 与 `TokenBucket` 分别按冷却间隔或令牌桶速率限制调用频率。 <DocHint label="场景覆盖" kind="detail" text="`CoolDown.for_command()` 支持读取场景级命令冷却覆盖配置。" />

### 内存缓存

`ExpiringTempDict` 是带有过期时间的内存临时字典，读取时自动清理过期项。

### 随机数

`Random` 与 `SecureRandom` 分别提供常规随机数与安全随机源（用于令牌或验证码）。

### HTTP 请求

`get_url()`、`post_url()` 与 `request_url()` 发起异步请求，`download()` 下载文件。

### 文本处理

`chunk_list()` 分块列表，`truncate_text()` 截断超长文本，`converter` 负责格式转换。

### URL 审核

`GlobalURLAllowlist`、`GlobalURLBlocklist`、`URLRule` 与 `evaluate_url_policy()` 校验外链放行策略。

## 运维辅助

`run_sys_command()` 执行系统命令，`restart` 触发重启，`send_email()` 发送告警邮件。

## 适配器接口

`akaribot.core.api.adapters` 收录仅供平台适配器使用的接口，与模块共有的 `Bot`、`SessionInfo`、消息元素等仍从 `akaribot.core.api` 导入。主要导出如下：

- **核心基类**：`ContextManager`（上下文管理）、`PlatformAPI`（RPC 绑定）、`Features`（平台能力）与 `BotState`（机器人权限快照）。
- **生命周期**：`client_init()` 初始化客户端与数据库，`client_cleanup()` 退出清理。
- **队列检查**：`check_queue()` 检查队列连接。
- **临时文件**：`Temp` 管理临时文件。
- **对象存储**：`S3Storage` / `S3StorageAPI` 上传外部对象存储。 <DocHint label="可选依赖" kind="limit" text="使用 S3 存储需要安装 core 的可选依赖组 `s3`。" />
- **按钮辅助**：`register_button_rows()` 与 `consume_button()` 负责按钮令牌记录与点击核销（配合 `RegisteredButton`、`ButtonState` 等类型）。
- **媒体辅助**：`compress_image()`、`compress_media_chain()`、`image_split()` 与 `resolve_media_path()` 处理图片压缩、长图切分与路径解析。

详细实现方式，参见[适配器开发](adapter-development.md)。

## 完整导出清单

所有公开类、函数、常量、签名与参数的完整索引，参见[完整 API 导出清单](api-reference.md)。
