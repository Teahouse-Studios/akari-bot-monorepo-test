---
order: 51
---

# say

此模块用于将指定内容按消息链格式解析后发送（跳过引用原消息）。模块级权限为超级用户。

## 消息渲染

### `say`

<CommandUsage usage="say <display_msg>" :params="['display_msg=要复述的消息内容']" permission="superuser" />

将输入内容按消息链格式解析并发送，跳过引用原消息。<DocHint kind="detail" label="AT 码转换">含平台前缀的用户 ID 会转为 AT 码提及用户，参见[占位符](../../../core/docs/placeholders.md)。</DocHint>

<ChatExample
  :messages="[
    { role: 'user', text: '~say 今晚 23:00 例行维护，请提前保存。' },
    { role: 'bot', text: '今晚 23:00 例行维护，请提前保存。' },
  ]"
/>

### `say md`

<CommandUsage usage="say md <display_msg>" :params="['display_msg=要复述的消息内容']" permission="superuser" />

此命令按照 Markdown 格式复述指定内容，并附加按钮示例。

<ChatExample
  :messages="[
    { role: 'user', text: '~say md **维护通知**：今晚 23:00 重启。' },
    { role: 'bot', markdown: true, text: '**维护通知**：今晚 23:00 重启。' },
  ]"
/>
