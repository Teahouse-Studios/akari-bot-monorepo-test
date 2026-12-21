---
order: 20
---

# config

在聊天中读取、写入与删除配置项，命令仅限超级用户执行。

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

写入配置项并按输入格式自动解析值，新增不存在的键前会要求确认。<DocHint kind="rule" label="值解析" text="`true`/`false` 转换为布尔值，数字转换为数值，`[...]` 按 JSON 解析为列表，其余作为字符串。" /><DocHint kind="detail" label="密钥表" text="指定 `-s` 时核心配置写入 `[secret]`，平台与模块配置写入对应的 `_secret` 配置表。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~config write enable_joke false' },
    { role: 'bot', key: 'message.success' },
    { role: 'divider', text: '写入密钥配置（-s）' },
    { role: 'user', text: '~config write bot_token sk-demo-token bot_demo -s' },
    {
      role: 'bot',
      key: 'message.success',
      hint: { label: '写入目标', kind: 'detail', text: '传入 `-s` 后写入 `config/bot_demo.toml` 的 `[bot_demo_secret]` 配置表。' },
    },
  ]"
/>

### `config delete`

<CommandUsage usage="config delete <k> [<table_name>]" :params="['k=配置项键名', 'table_name=配置表名，省略时查主表']" permission="superuser" :aliases="['cfg delete']" />

删除指定配置项，使其恢复为默认值。<DocHint kind="detail" label="表名规则" text="省略配置表名时从主配置表删除，表名格式为 `bot_<平台>` 与 `module_<模块>`。" /><DocHint kind="detail" label="写入机制">只读配置在内部临时解锁提交，完整机制参见[配置](../../../core/docs/config.md)。</DocHint>

<ChatExample
  :messages="[
    { role: 'user', text: '~config delete enable_joke' },
    { role: 'bot', key: 'message.success' },
  ]"
/>
