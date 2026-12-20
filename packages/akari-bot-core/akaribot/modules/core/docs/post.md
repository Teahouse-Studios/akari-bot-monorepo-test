---
order: 53
---

# post

向指定场景或全部启用场景推送主动消息，执行前会请求确认，命令仅限超级用户执行。

## 主动推送

### `post`

<CommandUsage usage="post <target> <post_msg>" :params="['target=目标场景 ID，必须带平台前缀', 'post_msg=推送内容，支持 KE 码']" permission="superuser" />

向指定场景推送主动消息。<DocHint kind="rule" label="前缀要求" text="目标场景 ID 必须包含平台前缀，缺少前缀时机器人会提示当前场景的前缀。" /><DocHint kind="detail" label="占位符">`<post_msg>` 支持 KE 码（富媒体消息占位符，参见[占位符](../../../core/docs/placeholders.md)）。</DocHint>

<ChatExample
  scope="qq.group"
  :messages="[
    { role: 'user', text: '~post QQ|Group|891405623 今晚 23:00 例行维护。' },
    {
      role: 'bot',
      lines: [
        { key: 'core.message.post.confirm', params: { target: 'QQ|Group|891405623' } },
        '今晚 23:00 例行维护。',
      ],
      hint: { kind: 'rule', label: '二次确认', text: '执行前必须确认，回复“是”后发出推送。' },
    },
    { role: 'user', text: '是' },
    { role: 'bot', key: 'core.message.post.success' },
  ]"
/>

### `post global`

<CommandUsage usage="post global <post_msg>" :params="['post_msg=广播内容，支持 KE 码']" permission="superuser" />

向全部已启用的场景广播主动消息。

<ChatExample
  scope="qq.group"
  :messages="[
    { role: 'user', text: '~post global 全部群聊将于今晚 23:00 重启。' },
    {
      role: 'bot',
      lines: [
        { key: 'core.message.post.global.confirm' },
        '全部群聊将于今晚 23:00 重启。',
      ],
      hint: { kind: 'rule', label: '二次确认', text: '广播影响范围广，回复“是”后才会开始发送。' },
    },
    { role: 'user', text: '是' },
    { role: 'bot', key: 'core.message.post.success' },
  ]"
/>
