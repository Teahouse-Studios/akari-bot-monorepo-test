---
title: 公开 API（进阶）
order: 131
tab_group: public-api
tab_label: 进阶
---

# 公开 API（进阶）

本文整理底层运行、跨进程通信、运维辅助与适配器专用的公开接口。模块开发常用接口参见[公开 API（基础）](public-api.md)。

## API 版本兼容

- `akaribot.core.api.__api_version__` 读取 `akaribot.core.registry.CORE_API_VERSION`，各成员包在 `manifest.toml` 的 `requires_core_api` 中声明兼容的核心 API 版本区间。
- 包注册前框架会校验兼容区间，版本超出区间时拒绝注册并记录原因。
- `__all__` 列出全部公开导出名称，新增导出时必须同步更新 `__all__` 与来源映射。 <DocHint label="延迟解析" kind="detail" text="未就绪的配置相关符号支持首次访问时延迟解析，确保 CLI 可以在配置加载前读取 `__api_version__`。" />

## 命令解析

### `CommandParser`

按命令模板解析输入，通过 `return_formatted_help_doc(locale=None)` 生成按权限过滤的帮助文本。

### 命令解析辅助函数

- `split_command(command)`：按空白与匹配引号将命令字符串切分为带间隔信息的 token 列表。
- `parse_template(argv, depth=0)`：将命令模板字符串解析为 `Template` 对象列表。
- `parse_argv(argv, templates)`：根据 `Template` 列表匹配并解析参数序列。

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

## 跨进程通信

### `ServerAPI`

平台进程调用 Server 的 RPC 入口，涵盖消息与事件投递、触发 Hook、主动推送、异常上报与运行状态查询。

### `PlatformAPI`

Server 调用平台进程的 RPC 入口，涵盖收发消息、撤回、群组管理操作、权限查询、表情回应、输入状态与 OneBot 扩展调用。

### `RpcError`

RPC 异常基类，子类区分节点无法连接、超时、取消、方法不存在与协议错误（参见 [JobQueue](queue.md#rpc-调用)）。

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
