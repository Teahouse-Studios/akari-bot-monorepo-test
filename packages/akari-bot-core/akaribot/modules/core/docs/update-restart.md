---
order: 59
---

# update&restart

此模块用于更新机器人并重启进程。模块内的命令均需要超级用户权限。

## 命令

### `update&restart`

<CommandUsage usage="update&restart [--force]" permission="superuser" excluded="Web" :options="[{flag: '--force', desc: '跳过确认，强制重置与更新源代码并强制重启'}]" :aliases="['u&r']" />

先执行更新，再按 `restart` 流程退出并由守护进程重启全部子进程。<DocHint kind="limit" label="运行条件" text="仅在子进程模式下可用，在 Web 平台中不可用。" /><DocHint kind="rule" label="确认与中止" text="默认需要先确认并等待其他命令结束，更新未成功时取消重启并提示。\n指定 `--force` 时跳过确认与等待。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~update&restart --force' },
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
      ],
    },
    { role: 'bot', key: 'core.message.restart.restarting', hint: { kind: 'detail', label: '强制模式', text: '指定 `--force` 时发送报告后直接进入重启流程。' } },
  ]"
/>
