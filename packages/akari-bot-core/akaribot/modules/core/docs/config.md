---
order: 20
---

# config

此模块可以读取、写入和删除配置项。模块级权限为超级用户。

## 配置读写

### `config get`

<CommandUsage usage="config get <k> [<table_name>]" :params="['k=配置项键名', 'table_name=配置表名，省略时查主表']" permission="superuser" :aliases="['cfg get']" />

读取指定配置项的值。<DocHint kind="detail" label="默认配置表" text="省略配置表名时在 `config.toml` 主配置表中查找。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~config get auto_purge_crontab' },
    { role: 'bot', text: '0 0 * * *' },
  ]"
/>

### `config write`

<CommandUsage usage="config write <k> <v> [<table_name>] [-s]" :params="['k=配置项键名', 'v=配置值，按类型解析', 'table_name=配置表名，省略时写主表']" permission="superuser" :options="[{flag: '-s', desc: '是否为密钥配置项'}]" :aliases="['cfg write']" />

写入配置项并按输入格式自动解析值。<DocHint kind="rule" label="值解析" text="`true`/`false` 转为布尔值，数字转为数值，`[...]` 按 JSON 解析为列表，其余作为字符串。" /><DocHint kind="detail" label="密钥表" text="指定 `-s` 时核心配置写入 `[secret]`，平台与模块配置写入对应的 `_secret` 配置表。" /><DocHint kind="rule" label="新建确认" text="写入尚不存在的键会改变配置文件结构，执行前会要求确认。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~config write enable_joke false' },
    { role: 'bot', key: 'message.success' },
  ]"
/>

### `config delete`

<CommandUsage usage="config delete <k> [<table_name>]" :params="['k=配置项键名', 'table_name=配置表名，省略时查主表']" permission="superuser" :aliases="['cfg delete']" />

删除指定配置项，使其恢复为默认值。<DocHint kind="detail" label="表名规则" text="省略配置表名时从主配置表删除，表名格式为 `bot_<平台>` 与 `module_<模块>`。" /><DocHint kind="detail" label="写入机制">只读配置直接写入会被 `CFGManager` 拒绝，内部通过 `edit_write()` 与 `edit_delete()` 临时解锁提交，完整机制参见[配置](../../../core/docs/config.md)。</DocHint>

<ChatExample
  :messages="[
    { role: 'user', text: '~config delete enable_joke' },
    { role: 'bot', key: 'message.success' },
  ]"
/>
