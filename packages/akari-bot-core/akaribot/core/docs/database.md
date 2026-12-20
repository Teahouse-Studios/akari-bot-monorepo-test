---
title: 数据库
order: 50
tab_group: database
tab_label: 基础
---

# 数据库

模块需要持久化数据时，继承 `DBModel` 定义模型即可，创建数据表与连接生命周期由框架统一管理。

数据库层采用以下 2 项核心设计：

- **数据分库存储**：需要长期保存的业务数据通过 `default` 连接写入主数据库，可随时重建的本机缓存通过 `local` 连接单独存储。
- **通过 Union 实体统一跨平台身份**：平台原生账号或场景 ID 可能变动，且同一用户可能跨平台绑定多个账号，因此业务数据统一关联至持久化 `union_id`。

## 在模块中定义数据模型

模块自有模型放在 `database/models.py` 中，继承 `akaribot.core.api.DBModel` 并在 `Meta.table` 指定表名。

示例：

```python
from tortoise import fields

from akaribot.core.api import DBModel


class MyModuleData(DBModel):
    union_id = fields.CharField(max_length=512, db_index=True)
    payload = fields.JSONField(default={})

    class Meta:
        table = "module_my_data"
```

说明：

- 继承 `DBModel` 后，可直接调用 `get_by_target_id()` 与 `get_by_sender_id()` 按会话或 Union 查询记录。
- 新增数据表必须在所属成员包 `manifest.toml` 的 `owned_tables` 中登记。 <DocHint label="自动发现" kind="detail">框架启动时自动收集各成员包的 `DBModel` 并注册至 `models` 应用，供数据清理与 <CommandInline command="database" /> 命令识别所属包及表结构。</DocHint>

## 进阶阅读

- Union 实体、并发写入、双连接布局、数据库迁移与热重载机制，参见[数据库（进阶）](database-advanced.md)。
- `owned_tables` 清单字段说明，参见[模块开发（进阶）](module-development-advanced.md#模块清单)。
