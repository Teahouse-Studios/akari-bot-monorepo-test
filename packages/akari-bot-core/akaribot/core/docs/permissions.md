---
title: 权限
order: 30
tab_group: permissions
tab_label: 基础
---

# 权限

AkariBot 将权限按角色分层校验，在 `module()` 或命令装饰器上声明门槛即可生效。

## 权限分层速查

权限由低到高分为 <DocMetric name="core.permission_levels" /> 层，按使用场景选择对应门槛即可：

<FactList source="core.permission_levels" />

框架按 `required_base_superuser` → `required_superuser` → `required_admin` 的顺序校验，任一项未通过即拒绝执行。

## 在代码中声明权限

### 模块级权限

在 `module()` 中声明的权限对模块内全部命令生效。

示例：

```python
from akaribot.core.api import module

demo = module("demo", required_admin=True)
```

说明：

- 非基础模块仍需要在场景内执行 <CommandInline command="module enable" /> 后才可使用。 <DocHint label="启用例外" kind="rule" text="`required_superuser=True` 仅允许超级用户启用。\n`available_without_enable=True` 免启用。" />

### 命令级权限

`@<模块>.command()` 与 `@<模块>.regex()` 接受同名的 3 个布尔参数，用于为单个入口追加更严格的要求。

示例：

```python
@demo.command("export <target>", required_superuser=True)
async def _(msg, target: str):
    ...
```

命令级权限仅能在模块级权限的基础上提高要求，不能降低限制门槛。

运行时也可调用 `await msg.check_permission()` 或 `msg.check_super_user()` 动态判断权限。

### 机器人平台权限

通过 `required_bot_permissions` 声明模块在启用前要求机器人具备的平台权限。

示例：

```python
demo = module("demo", required_bot_permissions=["can_manage_messages"])
```

可选字段对应 `BotState` 的 <DocMetric name="core.platform_permissions" /> 个属性，按类别说明如下：

<FactList source="core.platform_permissions" />

说明：

- `event` 与 `regex` 模块自动附带 `can_read_all_messages`，`rss` 模块自动附带 `can_send_proactive_messages`。
- 仅当平台明确返回 `False` 时判定为缺少权限。 <DocHint label="未知状态" kind="detail">平台返回 `None` 或查询失败时按未知状态放行。<CommandInline command="module enable all" /> 会跳过缺少机器人权限的模块。</DocHint>

## 进阶阅读

- 场景管理员、超级用户、基础超级用户与单模块授权命令，参见[权限（进阶）](permissions-advanced.md)。
- 模块声明与命令模板说明，参见[模块开发](module-development.md)。
