---
title: 配置（进阶）
order: 41
tab_group: config
tab_label: 进阶
---

# 配置（进阶）

本文说明配置文件布局、全局默认层合并、只读约束、文件锁与版本迁移规则。模板声明与读取方式参见[配置](config.md)。

## 配置文件布局

公开配置与密钥配置保存在同一文件中，通过 `_secret` 表名后缀区分。常见配置文件如下：

| 文件 | 配置表 | 用途 |
| --- | --- | --- |
| `config.toml` | `[config]`、`[secret]` 及顶层 `default_locale`、`config_version` | 核心配置与核心密钥 |
| `jobqueue.toml` | `[jobqueue]`、`[jobqueue_secret]` | 通信后端与 Hub 令牌 |
| `s3.toml` | `[s3]`、`[s3_secret]` | 对象存储 |
| `smtp.toml` | `[smtp]`、`[smtp_secret]` | 邮件上报 |
| `webrender.toml` | `[webrender]` | 网页渲染 |
| `bot_<平台>.toml` | `[bot_<平台>]`、`[bot_<平台>_secret]` | 适配器配置 |
| `module_<模块>.toml` | `[module_<模块>]`、`[module_<模块>_secret]` | 模块配置 |

实例根目录由环境变量 `AKARI_INSTANCE_DIR` 指定，未设置时使用进程当前目录。 <DocHint label="配置覆盖" kind="detail" text="配置目录可通过环境变量 `AKARI_CONFIG_PATH` 单独覆盖。" />

## 全局默认层

`config/global/` 存放只读的默认配置文件（`<表名>.global.toml` 或 `<表名>.global.json`）。

加载时，`CFGManager` 先读取全局层，再与用户层 `config/<表名>.toml` 递归合并。

示例：

```toml
# config/global/config.global.toml
[config]
command_prefix = ["~"]

# config/config.toml
[config]
command_prefix = ["!"]  # 仅覆盖这一项，其余键沿用全局值
```

说明：

- 用户层优先覆盖同名的标量、列表与子表。写入、删除与注释修复仅作用于用户层，`config/global/` 始终只读。
- 删除用户层中的某个键后，该键自动回退至全局默认值。 <DocHint label="整文件删除" kind="detail" text="删除整个用户配置文件后，所有配置项均使用全局默认层。" /> <DocHint label="多实例回退" kind="detail" text="多实例部署下，适配器实例表（例如 `bot_telegram-alt`）缺失的键回退至平台基础配置表，写入仅作用于对应实例表。" />

## 进阶机制

### 只读约束

守护进程启动子进程前设置 `AKARI_CONFIG_READONLY=1`，平台进程与 Server 仅可读取配置，仅 `pre-init` 补全、启动密钥初始化与 <CommandInline command="config" /> 具备写入权限。 <DocHint label="写入异常" kind="rule" text="只读模式下尝试写入配置时，框架会抛出 `ConfigOperationError`。" />

### 文件锁

写入前必须获取文件锁 `config/.config.lock` 并通过原子替换写入磁盘。 <DocHint label="锁期限" kind="limit" text="锁最长等待 10 秒，写入先写临时文件再调用 `os.replace` 替换。" /> <DocHint label="热加载" kind="detail" text="文件变更后最多延迟 1 秒重新加载，文件被清空时保留有效内存缓存。" />

### 版本迁移

- `config.toml` 的 `config_version` 由 `akaribot.core.config.update` 负责升级。
- 其他配置文件的迁移脚本存放在所属包的 `config_migrations/` 目录，文件名以 4 位数字编号开头。 <DocHint label="初始编号" kind="rule" text="新配置文件使用 `manifest.toml` 的 `config_schema_version` 作为初始版本，首个迁移编号必须为该值加 1，后续依次递增。" />

## 相关文档

- 模块配置清单字段说明，参见[模块开发（进阶）](module-development-advanced.md#模块清单)。
- 配置注释的维护方式，参见[本地化](i18n.md)。
- `pre-init` 在启动流程中的位置，参见[架构（进阶）](architecture-advanced.md#生命周期)。
