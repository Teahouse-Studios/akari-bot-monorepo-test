---
order: 56
---

# restart

此模块用于重启全部子进程。模块级权限为超级用户。

## 命令

### `restart`

<CommandUsage usage="restart [--force]" permission="superuser" excluded="Web" :options="[{flag: '--force', desc: '跳过确认与等待强制重启'}]" />

通知守护进程重启机器人的全部子进程。<DocHint kind="limit" label="运行条件" text="仅在子进程模式下可用，在 Web 平台中不可用。" /><DocHint kind="detail" label="重启流程" text="执行前将发起会话写入 `data/private/<client>/.cache_restart_author`。\nServer 返回退出码 33 后由守护进程重启全部子进程，完成后在原场景发送提示。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~restart' },
    { role: 'bot', key: 'core.message.restart.wait', params: { count: 1 }, hints: [{ kind: 'rule', label: '确认流程', text: '默认先确认再等待在执行命令结束。确认发送失败则取消并提示改用 `--force`。' }, { kind: 'rule', label: '超时机制', text: '60 秒后仍有命令未结束时，提示超时并强制重启。' }] },
    { role: 'user', text: '~restart' },
    { role: 'bot', key: 'core.message.restart.in_progress', hint: { kind: 'detail', label: '防重入', text: '已有重启处于等待或执行状态时，再次发送会返回此提示。' } },
    { role: 'user', text: '~restart --force' },
    { role: 'bot', key: 'core.message.restart.restarting', hint: { kind: 'rule', label: '强制升级', text: '指定 `--force` 时跳过确认与等待，并将等待中的重启立即转为强制重启。' } },
  ]"
/>
