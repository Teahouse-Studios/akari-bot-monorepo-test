---
order: 55
---

# jobqueue

清空数据库后端的 JobQueue 任务队列。仅限超级用户执行。

## 命令

### `jobqueue clear`

<CommandUsage usage="jobqueue clear" permission="superuser" />

清空数据库后端的 JobQueue 任务队列。<DocHint kind="limit" label="影响范围" text="正在执行的任务也会一并删除。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~jobqueue clear' },
    { role: 'bot', key: 'message.success' },
  ]"
/>
