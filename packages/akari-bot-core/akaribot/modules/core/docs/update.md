---
order: 58
---

# update

在聊天中更新机器人及其依赖项，命令仅限超级用户执行。

## 命令

### `update`

<CommandUsage usage="update [--force]" permission="superuser" :options="[{flag: '--force', desc: '强制重置与更新源代码'}]" />

调用 CLI 子进程更新机器人及其依赖包，并返回成功、失败与跳过的执行报告。<DocHint kind="detail" label="执行方式" text="通过 CLI 子进程执行 `akaribot module update`，配置写入与迁移均由 CLI 完成。" /><DocHint kind="limit" label="环境限制" text="在使用 Nuitka 打包的运行环境下，此命令会拒绝执行并提示手动下载新版本完成替换。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~update' },
    {
      role: 'bot',
      lines: [
        {
          key: 'core.message.update.report.success',
          params: {
            updated: 3,
            source: {
              key: 'core.message.update.report.source',
              params: { path: '/usr/local/bin/akaribot', returncode: 0 },
            },
          },
        },
        {
          key: 'core.message.update.report.line_updated',
          params: {
            items: {
              parts: [
                'akari-bot-core',
                { key: 'message.delimiter' },
                'akari-bot-module-dice',
                { key: 'message.delimiter' },
                'akari-bot-module-petal',
              ],
            },
          },
        },
        {
          key: 'core.message.update.report.reload_pending',
          params: { items: 'akari-bot-core' },
        },
      ],
      hint: { kind: 'detail', label: '热加载状态', text: '存在未热加载的包时提示执行 `~restart`，全部完成热加载时报告会直接说明该状态。' },
    },
    { role: 'divider', text: '强制更新（--force）' },
    { role: 'user', text: '~update --force' },
    {
      role: 'bot',
      lines: [
        {
          key: 'core.message.update.report.success',
          params: {
            updated: 1,
            source: {
              key: 'core.message.update.report.source',
              params: { path: '/usr/local/bin/akaribot', returncode: 0 },
            },
          },
        },
        { key: 'core.message.update.report.line_updated', params: { items: 'akari-bot-core' } },
        { key: 'core.message.update.report.reloaded' },
      ],
      hint: { kind: 'detail', label: '强制同步', text: '传入 `--force` 时向 CLI 透传该选项，覆盖本地改动并强制更新源码。' },
    },
  ]"
/>
