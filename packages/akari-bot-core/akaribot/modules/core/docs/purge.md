---
order: 17
---

# purge

此模块用于清理实例缓存。模块级权限为超级用户。

## 命令

### `purge`

<CommandUsage usage="purge" permission="superuser" />

清空实例的 `cache/` 目录。<DocHint kind="detail" label="空目录" text="目录为空时返回提示信息。" /><DocHint kind="detail" label="定时清理" text="模块同时按 `auto_purge_crontab`（默认 `0 0 * * *`，定义于 `config/global/config.global.toml`）执行相同范围的定时清理。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~purge' },
    { role: 'bot', key: 'core.message.purge.success' },
  ]"
/>
