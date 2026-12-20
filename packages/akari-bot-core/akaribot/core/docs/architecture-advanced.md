---
title: 架构（进阶）
order: 101
tab_group: architecture
tab_label: 进阶
---

# 架构（进阶）

本文面向适配器开发者与框架维护者，说明实例的进程模型、计划任务、启动顺序、退出码、重启机制与关闭顺序。核心角色与消息收发流程参见[架构（基础）](architecture.md)。

## 进程模型

### Server 初始化

Server 启动时依次构建并启用语言快照、初始化数据库与模块、注册队列节点并等待就绪，最后在后台投递重启提示，同时保持对关闭信号的响应。

主循环同时监听关闭事件与队列轮询任务。轮询器异常退出时，Server 进程立即退出并交由守护进程重启。

### 计划任务

`SchedulerLifecycle` 统一管理模块任务与核心任务：

- `CronTrigger` 与 `DateTrigger` 按设定时间触发，`IntervalTrigger` 按 `schedule_interval_multiplier` 缩放间隔。 <DocHint label="并发限制" kind="limit" text="同一任务同时仅运行 1 个实例（`max_instances=1`）。" />
- 卸载、重载或关闭前，调度器进入维护时段，停止接收并拒绝新任务，同时等待启动中任务就绪并终止运行中任务。

## 生命周期

### 启动顺序

1. 守护进程确定语言并生成初始 `config.toml`（首次运行仅含 `default_locale` 与 `config_version`）。
2. `pre-init` 子进程补全配置默认值，调用 `init_db(generate_schemas=True)` 创建数据表并执行启动迁移。
3. 守护进程校验同平台适配器实例无重复登录信息与端口冲突后，逐个启动平台进程。
4. 若使用内置 `websocket` 后端（`embedded` 模式），守护进程先启动 Hub 并等待其就绪。
5. 守护进程启动 Server 进程，此后持续监控各子进程状态。

### 退出码

<FactList source="core.exit_codes" />

### 重启机制

执行 <CommandInline command="restart" /> 时，Server 通知主循环清理资源并以退出码 `33` 退出。 <DocHint label="WebUI 发起" kind="detail" text="Web 进程优先请求 Server 执行重启，连接失败时直接以退出码 `33` 退出。" />

守护进程收到退出码 `33` 后，按“平台进程 → Server → Hub”顺序停止子进程并重启。 <DocHint label="完成提示" kind="detail" text="新 Server 会在后台等待目标平台就绪后发送重启完成提示。" />

### 关闭顺序

Server 退出时，`cleanup_sessions()` 按固定顺序释放资源：

1. 停止接收新任务，并等待正在处理的队列任务完成。
2. 取消消息处理器并关闭计划任务调度器。
3. 停止后台初始化、终止模块运行环境并执行已注册的清理回调。
4. 停止队列轮询器，依次关闭队列、WebRender 与数据库连接。

守护进程按“平台进程 → Server → Hub”的顺序终止子进程。Hub 最后退出，以确保关闭信号与结果正常传递。

## 相关文档

- 模块命令编写与交互流程，参见[模块开发](module-development.md)与[消息 API](message-api.md)。
- 平台接入与上下文管理实现，参见[适配器开发](adapter-development.md)。
- 跨进程 RPC 与信号机制说明，参见 [JobQueue](queue.md)。
- 配置分层与数据库初始化约束，参见[配置](config.md)与[数据库](database.md)。
