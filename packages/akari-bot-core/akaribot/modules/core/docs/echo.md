---
order: 52
---

# echo

此模块可以原文复述消息内容。模块级权限为超级用户。

## 命令

### `echo`

<CommandUsage :usage="['echo', 'echo [<display_msg>]']" :params="['display_msg=要原文复述的消息内容']" permission="superuser" />

按纯文本原文复述输入内容，跳过消息元素解析。<DocHint kind="detail" label="省略参数" text="省略参数时会等待你发送下一条消息，并复述该消息的显示文本。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~echo' },
    { role: 'bot', key: 'core.message.echo.prompt', hint: { kind: 'detail', label: '交互输入', text: '此时等待你的下一条消息作为复述内容。' } },
    { role: 'user', text: '今晚 20:00 开始联机，记得更新整合包。' },
    { role: 'bot', text: '今晚 20:00 开始联机，记得更新整合包。' },
  ]"
/>
