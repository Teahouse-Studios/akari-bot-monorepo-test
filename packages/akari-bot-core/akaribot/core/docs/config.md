---
title: 配置
order: 40
tab_group: config
tab_label: 基础
---

# 配置

在 AkariBot 中声明配置无需手动解析 TOML。定义一个配置模板类后，文件生成、默认值补全与字段注释均由框架处理。

配置系统遵循以下 3 条原则：

- **2 层合并**：`config/global/` 存放只读的全局默认值，`config/` 存放当前实例的覆盖项。按需修改即可，删除覆盖字段后会恢复默认值。
- **模板即规则**：模块与适配器通过配置模板类声明字段名称、类型与默认值，业务代码直接读取类属性即可获取配置值。
- **运行阶段只读**：实例启动后的平台进程与 Server 均处于只读模式，避免多进程并发写入导致配置文件损坏。

## 配置模板

### 声明配置模板

在所属成员包的 `config.py` 中使用装饰器声明模板类，各装饰器对应关系如下：

| 装饰器 | 对应配置表 | 使用方 |
| --- | --- | --- |
| `@on_base_config()` | 配置表之外的顶层键 | `config.toml` 的 `default_locale`、`config_version` |
| `@on_config("config")` | `[config]` | 核心公开配置 |
| `@on_config("config", secret=True)` | `[secret]` | 核心密钥 |
| `@on_bot_config("telegram")` | `bot_telegram` | 适配器配置 |
| `@on_module_config("dice")` | `module_dice` | 模块配置 |

字段类型与默认值规则：

- 支持 `bool`、`datetime`、`date`、`float`、`int`、`list`、`str`，列表默认值写为 `[]`。 <DocHint label="占位符规则" kind="detail" text="无默认值生成 `<Replace me ...>`（读取返回 `None`）。键名统一转为小写。" />

### 读取配置值

在业务代码中直接读取模板类属性。 <DocHint label="读取异常" kind="rule" text="未声明字段抛 `AttributeError`，占位符返回 `None`，类型不符记警告并返回原值。" />

示例：

```python
from akaribot.core.api import CoreConfig

if CoreConfig.enable_analytics:
    ...
```

需要底层操作时，可通过 `CFGManager` 调用以下方法：

| 方法 | 说明 |
| --- | --- |
| `CFGManager.get(q, default=None, cfg_type=None, secret=False, table_name=None)` | 读取配置值，缺失时写入默认值 |
| `CFGManager.has(q, secret=False, table_name=None)` | 检查配置键是否存在 |
| `CFGManager.write(...)` | 写入配置（受只读模式限制） |
| `CFGManager.edit_write(...)`、`edit_delete(...)` | 交互式编辑写入与删除（需要获得明确授权） |
| `CFGManager.save()` | 仅保存内容发生变动的配置文件 |

### 补充字段注释

在模板类中声明字段后，必须在所属成员包的 `locales/zh_cn.json` 中添加对应注释，键名格式为 `config.comments.<表名>.<字段名>`。各类配置表名约定如下：

- 核心公开表为 `config`，核心密钥表为 `secret`。
- 适配器表为 `bot_<平台>`，密钥表为 `bot_<平台>_secret`。
- 模块表为 `module_<模块>`，密钥表为 `module_<模块>_secret`。

生成配置文件时注释会一并写入。 <DocHint label="切换语言" kind="detail" text="切换 `default_locale` 后，`CFGManager.repair_i18n_comments()` 会按新语言重写用户层注释。" />

## 进阶阅读

- 配置文件布局、全局默认层、只读约束、文件锁与版本迁移，参见[配置（进阶）](config-advanced.md)。
- 配置注释的维护方式，参见[本地化](i18n.md)。
