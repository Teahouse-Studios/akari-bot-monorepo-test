---
title: 权限（进阶）
order: 31
tab_group: permissions
tab_label: 进阶
---

# 权限（进阶）

本文说明运行时权限管理命令与单模块角色授权机制。代码声明方式参见[权限](permissions.md)。

## 运行时权限管理

### 场景管理员

场景自定义管理员以 Union ID 保存在 `TargetUnionInfo.custom_admins`，同一用户绑定的多个平台账号共享该权限。

`admin` 模块提供以下命令（模块本身要求场景管理员权限）：

| 命令 | 说明 |
| --- | --- |
| <CommandInline command="admin add <user>" /> | 添加场景自定义管理员 <DocHint label="校验规则" kind="rule" text="需要与发送者处于同一平台，目标已是原生管理员时拒绝添加。" /> |
| <CommandInline command="admin remove <user>" /> | 移除场景自定义管理员 <DocHint label="安全确认" kind="rule" text="移除自己时要求确认。" /> |
| <CommandInline command="admin list" /> | 列出当前场景的自定义管理员 |

### 超级用户

超级用户由 `superuser` 模块（别名 `su`）管理，`<user>` 必须为形如 `QQ|284719305` 的完整用户 ID。常用命令如下：

| 命令 | 说明 |
| --- | --- |
| <CommandInline command="superuser add <user>" /> | 标记为超级用户 <DocHint label="首次初始化" kind="detail" text="数据库中尚无该用户记录时，先交互确认并初始化 Union。" /> |
| <CommandInline command="superuser remove <user>" /> | 撤销超级用户标志 <DocHint label="安全确认" kind="rule" text="移除自己时要求确认。" /> |

### 基础超级用户

`base_superuser` 仅能通过 `config.toml` 的 `[config]` 配置表维护（支持列表或单个字符串）。

在初始化前阶段（`pre-init`），名单中的账号会自动写入数据库并标记为超级用户。

<NoticeBox type="danger" title="谨慎授予超级用户">

超级用户可以执行 <CommandInline command="config" />、<CommandInline command="eval" />、<CommandInline command="restart" />、<CommandInline command="module unload" /> 等高危命令，也可以通过 <CommandInline command="auth" /> 转授模块权限。

该权限仅应授予具备机器人后端与配置文件访问权限的人员。

</NoticeBox>

## 角色授权

### 单模块授权

超级用户可通过 `auth` 模块将单个 `required_superuser` 模块的执行权授予普通用户。常用命令如下：

| 命令 | 说明 |
| --- | --- |
| <CommandInline command="auth add <user> <module>" /> | 授予指定模块的超级用户执行权（要求确认口令，按模块名称匹配） |
| <CommandInline command="auth remove <user> <module>" /> | 撤销当前发送者授予的权限 |
| <CommandInline command="auth list <user>" /> | 列出该用户持有的模块授权 |

授权记录保存在 `SenderUnionInfo.sender_data["module_auth"]`。 <DocHint label="自动失效" kind="rule" text="授权者失去超级用户身份时，其授予的权限自动失效。" />

## 相关文档

- `check_bot_state()` 与平台原生权限实现，参见[适配器开发](adapter-development.md)。
- 权限不足问题的排查步骤，参见[常见问题](faq.md#提示权限不足)。
- 内置管理命令的完整示例，参见[内置模块](../../modules/core/docs/module.md)。
