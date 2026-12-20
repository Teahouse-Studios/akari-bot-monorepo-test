---
title: JobQueue（进阶）
order: 111
tab_group: queue
tab_label: 进阶
---

# JobQueue（进阶）

本文说明 JobQueue 的配置项与底层运行机制。常用 RPC 调用、广播信号与后端选型参见 [JobQueue（基础）](queue.md)。

## 队列配置

<ModuleConfig table="jobqueue" secret />

<ModuleConfigFields table="jobqueue" />

<ModuleConfigFields table="jobqueue_secret" />

配置要点：

- **内置模式（`embedded`）**：通过 `jobqueue_websocket_mode` 启用，从 `jobqueue_websocket_url` 解析监听地址。 <DocHint label="监听限制" kind="limit" text="内置模式仅接受回环地址的 `ws` 连接。" />
- **外部模式（`external`）**：连接独立部署的 Hub，必须使用 `wss` 并配置共享令牌。 <DocHint label="自动生成" kind="detail" text="节点 ID 与 WebSocket 令牌为空时，在 `pre-init` 阶段自动生成。" />

## 底层机制

### 节点身份

每个进程同时拥有 2 个身份标识：

- `peer_id`：启动时生成，用于将请求定向发送至指定进程。
- `service`：固定服务组名称（例如 `Server`、`QQ`），同组节点竞争认领常规 RPC 请求，单次请求仅由一个节点处理。

节点生命周期状态依次为 `starting` → `ready` → `maintenance` → `draining` → `stopped`。`check_job_queue()` 注册实例并切换至 `ready`。 <DocHint label="心跳周期" kind="limit" text="节点每 15 秒刷新注册信息、每 10 秒核对注册表，超过 45 秒未刷新判定为离线。" />

### 消息路由

`core.alive.Alive` 为进程内路由缓存，仅复用注册表确认的记录。 <DocHint label="粘性路由" kind="detail" text="需要将同一业务键固定路由至同一实例时，可通过 `ServiceRoute` 按 Rendezvous Hash 从 `ready` 实例中选取目标。" />

### 数据表

<ModuleData tables="job_queues,job_queue_peers" />

`job_queues` 存储任务记录（目标、来源、操作、参数、状态、认领者与结果），`job_queue_peers` 维护节点注册表（角色、service、状态、能力、元数据与有效期）。

`database` 后端以 `pending` 条件原子认领任务，已完成任务的记录在调用方读取后删除。 <DocHint label="认领上限" kind="limit" text="每轮最多认领 100 条任务。" /> <DocHint label="定时清理" kind="detail" text="遗漏记录由后台定时任务每小时清理一次。" />

`websocket` 后端仅在内存中实时转发任务。

### 维护时段

进入维护时段后，节点停止认领新任务并等待已开始的任务完成，数据库热重载即在该时段内执行。

### 正常退出

- 关闭时，节点先广播 `draining`，等待正在执行的任务处理完毕后广播 `stopped`，并在会话与后台任务全部清理完毕后停止结果接收器。
- 轮询器异常退出时，节点会撤销注册并释放进程内等待对象。

## 相关文档

- JobQueue 在整体启动与关闭流程中的位置，参见[架构](architecture.md)。
- 适配器绑定 `PlatformAPI` 方法的实现方式，参见[适配器开发](adapter-development.md)。
- 维护时段与数据库热重载的配合方式，参见[数据库（进阶）](database-advanced.md#数据库迁移)。
