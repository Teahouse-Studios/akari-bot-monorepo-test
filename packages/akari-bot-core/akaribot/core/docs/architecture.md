---
title: 架构
order: 100
tab_group: architecture
tab_label: 基础
---

# 架构

从核心角色、工作区包布局到入站与出站消息流，帮助你快速建立 AkariBot 实例的整体图景。

按角色选择阅读范围：

- **模块开发者**：重点阅读本页的“核心角色”与“消息收发流程”，了解模块与 Server 的交互方式即可。
- **适配器开发者**：建议同时阅读[架构（进阶）](architecture-advanced.md)，掌握进程启动顺序、退出码策略、计划任务与关闭流程。
- **框架维护者**：重点核对进程锁、只读环境变量、共享宿主与跨进程路由边界。

## 核心角色

AkariBot 采用多进程与模块化多包架构。`core` 提供运行时与公共组件，内置模块、外部模块及平台适配器均作为独立成员包维护。

运行一个实例时，各进程分工如下：

| 进程 | 启动方式 | 职责 |
| --- | --- | --- |
| BotDaemon | `python -m akaribot.core.entrypoints.run` | 获取实例级锁，运行初始化前阶段（`pre-init`），启动并监控所有子进程 |
| `pre-init` | 守护进程独立启动 <DocHint label="启动方式" kind="detail" text="Windows 与 macOS 使用 `spawn`，Linux 使用 `forkserver`。" /> | 唯一可写入配置的进程，补充缺失配置项、创建数据表并执行迁移 |
| 平台进程 | 默认每个实例对应 1 个独立进程（名称为 `client_name`），也可合并至共享宿主进程 `adapters-host` | 对接聊天平台 SDK，保存消息上下文与按钮状态 |
| Server | 进程名称为 `server` | 解析命令与正则，执行模块逻辑，运行计划任务 |
| jobqueue-hub | 进程名称为 `jobqueue-hub` <DocHint label="启用条件" kind="detail" text="仅在启用内置 WebSocket 后端时启动。" /> | 维护节点连接，路由跨进程调用并转发控制信号 |

守护进程在启动子进程前设置环境变量 `AKARI_CONFIG_READONLY=1`，使平台进程与 Server 以只读方式访问配置。 <DocHint label="写入例外" kind="rule" text="仅 `pre-init` 进程在写入前清除该标记。" />

适配器进程支持以下 2 种运行机制：

- **无数据库模式**：在 `websocket` 后端下，聊天平台适配器进程默认以无数据库模式运行。 <DocHint label="快照机制" kind="detail" text="适配器通过 `ServerAPI` 获取缓存 3 秒的 Union 快照，并将策略查询与违规记录交由 Server 执行。" /> <DocHint label="常规例外" kind="detail" text="需要直接连接数据库的 `web` 适配器与 `database` 后端进程仍按常规流程初始化数据库。" />
- **共享宿主模式**：当 `[config].shared_adapter_host` 为 `true` 且轻量化适配器达到 2 个及以上时，守护进程会将它们合并至单个 `adapters-host` 进程并发运行。 <DocHint label="异常隔离" kind="detail" text="单个适配器异常时仅触发自身独立重启。" /> <DocHint label="独立进程" kind="detail" text="列在 `isolated_adapters` 中的适配器（默认包含 `telegram`）与 `web` 适配器仍以独立进程运行。" />

实例根目录下的 `.bot.lock` 用于防止同一实例重复启动。 <DocHint label="冲突退出" kind="limit" text="锁文件已被占用时，新进程会立即退出，退出码为 `1`。" />

## 代码结构

仓库采用多包工作区布局，各成员包按职责划分如下：

```text
packages/
  akari-bot-core/       akaribot.core 与内置模块 akaribot.modules.core
  akari-bot-s3/         akaribot.s3，core 的可选依赖组 s3
  akari-bot-smtp/       akaribot.smtp，core 的可选依赖组 smtp
  akari-bot-testing/    akaribot.testing
  akari-bot-cli/        akaribot.cli
  akari-bot-html2text/  内嵌的 html2text 副本
  akari-bot-assets-*/   字体、表情与品牌资源，分别单独打包
  modules/…             外部模块，导入路径 akaribot.modules.<名称>
  adapters/…            平台适配器，导入路径 akaribot.adapters.<名称>
```

说明：

- `akaribot`、`akaribot.modules`、`akaribot.adapters`、`akaribot.assets` 是无 `__init__.py` 的 PEP 420 命名空间目录。
- `akaribot.core`、`akaribot.s3`、`akaribot.smtp`、`akaribot.testing` 与各模块、适配器、资源包是常规包。
- `akaribot.core.services` 集中存放冷却、花瓣、小游戏、图像媒体、敏感词、会话与存储等核心业务服务，`akaribot.core.utils` 仅保留通用工具函数。
- `akaribot.core.runtime` 提供基于 `ContextVar` 的 `CoreRuntime` 运行时容器，以及按当前运行事件循环隔离的 `LoopLocalLock` 与 `LoopLocalEvent` 同步原语。
- 包发现以 `pyproject.toml` 声明的入口点为准，仅在入口点缺失时才扫描目录。
- 执行 `akaribot <子命令>` 时，命令行工具（CLI）通过子进程调用 `python -m akaribot.core.entrypoints.{run,registry,config,db,peers,modules,rpc,data,docs}`。 <DocHint label="工作进程" kind="detail" text="数据查询与 TUI 可启动驻留工作进程复用数据库连接，空闲后自动退出。" /> <DocHint label="兼容入口" kind="detail" text="仓库根目录保留 `bot.py` 与 `tester.py` 映射至当前实现。" />

## 消息收发流程

消息分为入站和出站 2 个方向。平台进程负责对接聊天平台 SDK，Server 负责解析消息与执行模块逻辑，两者通过 JobQueue 通信。

### 入站流程

1. 平台进程构造 `SessionInfo`（包含平台、场景、发送者、消息链与 `ctx_slot` 上下文槽位标识），再调用 `Bot.process_message()`。
2. `Bot.process_message()` 保存平台上下文并设置存活状态标记，通过 `ServerAPI.receive_message` 投递至 Server。处理结束后释放平台上下文。
3. Server 的 `parser()` 刷新会话信息，并执行 `SESSION_READY`、`SESSION_BEFORE_WAIT` 等 Hook。若当前存在等待该消息的任务，则优先交由该等待任务处理。
4. 消息分发至命令路径或正则路径。 <DocHint label="命令路径" kind="detail" text="先解析别名并按最长前缀匹配选定模块。\n未声明 `parallel=True` 的命令获取执行锁后，再由命令模板解析参数。" /> <DocHint label="正则路径" kind="detail" text="在 `REGEX_ROUTE` Hook 执行后遍历候选模块。" />
5. 模块处理函数通过 `MessageSession` 读取 `session_info`、`parsed_msg` 与 `trigger_msg`。

### 出站流程

1. `MessageSession.send_message()` 整理消息链，执行敏感词检查、媒体压缩与合规过滤。
2. 消息链经过 `OUTGOING_BEFORE_SEND` Hook 处理后，Server 通过 `PlatformAPI.send_message` 发起调用。
3. Server 依据 `owner_peer_id` 将调用路由至接收原始消息的平台进程，由其 `ContextManager` 执行实际发送并返回消息 ID。
4. 主动推送由 `Bot.post_message()` 发起，按场景组与消息通道筛选候选会话。 <DocHint label="备用重试" kind="detail" text="每个通道先请求首个候选会话，失败后按平台进程返回的备用会话列表依次重试。" />

## 下一步

Server 初始化、计划任务、启动顺序、退出码、重启机制与关闭顺序参见[架构（进阶）](architecture-advanced.md)。
