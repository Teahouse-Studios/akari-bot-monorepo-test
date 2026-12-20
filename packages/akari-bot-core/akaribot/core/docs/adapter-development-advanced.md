---
title: 适配器开发（进阶）
order: 91
tab_group: adapter-development
tab_label: 进阶
---

# 适配器开发（进阶）

本文说明平台适配器的多实例部署、配置模板与本地化约定。包结构、能力声明与入口注册参见[适配器开发（基础）](adapter-development.md)。

## 多实例

同一适配器支持并行启动多个实例，配置表名为 `bot_<平台>-<实例ID>`（例如 `bot_telegram-alt`）。 <DocHint label="实例命名" kind="rule" text="实例 ID 必须匹配 `[a-z0-9_]{1,24}`。" /> <DocHint label="冲突校验" kind="rule" text="启动前守护进程按 `manifest.toml` 中的 `credential_fields` 检查同平台实例的登录信息与监听端口，发现冲突时拒绝启动。" />

- 指定实例 ID 时，`Info.resolve_client_name(platform_name)` 返回 `平台-实例ID`，`platform_name` 保持不变。
- 实例配置表控制该实例的启用状态与差异配置，缺失项自动回退至平台基础配置表。

## 配置模板

- 适配器配置通过 `@on_bot_config("<平台>")` 声明，公开表名为 `bot_<平台>`，密钥表名为 `bot_<平台>_secret`。
- 配置注释在语言文件中的键名为 `config.comments.bot_<平台>.<字段名>`（密钥表附带 `_secret` 后缀）。

## 本地化

面向用户的文案仅在适配器包的 `locales/zh_cn.json` 中维护。

## 适配器专用接口

适配器与模块共有的 `Bot`、`SessionInfo`、消息元素等从 `akaribot.core.api` 导入，适配器专用的 `ContextManager`、`Features`、`BotState`、`client_init()`、`S3Storage` 等从 `akaribot.core.api.adapters` 导入。

完整接口列表参见[公开 API（进阶）](public-api-advanced.md#适配器接口)。

## 相关文档

- 跨进程 RPC 与信号机制说明，参见 [JobQueue](queue.md)。
- 配置分层与只读约束，参见[配置](config.md)。
- 本地化文案与插值规则，参见[本地化](i18n.md)。
- 适配器专用导出接口，参见[公开 API（进阶）](public-api-advanced.md#适配器接口)。
