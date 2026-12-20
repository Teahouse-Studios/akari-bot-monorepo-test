---
order: 17
---

# purge

清理实例缓存目录，命令仅限超级用户执行。

## 命令

### `purge`

<CommandUsage usage="purge" permission="superuser" />

清空实例的 `cache/` 目录。<DocHint kind="detail" label="定时清理" text="按 `auto_purge_crontab`（默认 `0 0 * * *`）定时清理，定义于 `config/global/config.global.toml`。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~purge' },
    { role: 'bot', key: 'core.message.purge.success' },
  ]"
/>
