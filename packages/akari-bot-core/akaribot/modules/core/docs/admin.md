---
order: 10
---

# admin

此模块用于管理当前场景的管理员名单与封禁名单，以及使机器人退出群聊。模块级权限为场景管理员。

## 场景管理员

### `admin add`

<CommandUsage usage="admin add <user>" :params="['user=带平台前缀的用户完整 ID']" permission="admin" />

将指定用户加入当前场景的机器人管理员名单。<DocHint kind="rule" label="ID 规则"><CommandInline command="bind whoami" /> 可查询带平台前缀的完整 ID（例如 `QQ|284719305`）。缺少前缀时机器人会提示先查询，平台原生管理员与已在名单中的用户无需重复添加。</DocHint>

<ChatExample
  :messages="[
    { role: 'user', text: '~admin add QQ|284719305' },
    { role: 'bot', key: 'core.message.admin.add.success', params: { sender: 'QQ|284719305' } },
  ]"
/>

### `admin remove`

<CommandUsage usage="admin remove <user>" :params="['user=带平台前缀的用户完整 ID']" permission="admin" />

将指定用户移出当前场景的机器人管理员名单。<DocHint kind="rule" label="自移除" text="移除自身时机器人会要求输入确认内容，确认后才移除。" /><DocHint kind="limit" label="原生管理员" text="平台原生管理员无法通过此命令移除。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~admin remove QQ|284719305' },
    { role: 'bot', key: 'core.message.admin.remove.success', params: { sender: 'QQ|284719305' } },
  ]"
/>

### `admin list`

<CommandUsage usage="admin list" permission="admin" />

此命令列出当前场景的管理员。名单按用户记录，展示时展开为该用户绑定的平台账号，一行对应一个用户。

<ChatExample
  :messages="[
    { role: 'user', text: '~admin list' },
    {
      role: 'bot',
      lines: [
        { key: 'core.message.admin.list' },
        'QQ|284719305',
      ],
    },
  ]"
/>

## 场景封禁

### `admin ban`

<CommandUsage usage="admin ban <user>" :params="['user=带平台前缀的用户完整 ID']" permission="admin" :aliases="['ban']" />

禁止指定用户在当前场景使用机器人。<DocHint kind="limit" label="自身限制" text="发送者自身无法被封禁。" /><DocHint kind="rule" label="封禁范围" text="封禁记录按用户保存，同一用户绑定的其他平台账号一并受限。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~admin ban QQ|284719305' },
    { role: 'bot', key: 'core.message.admin.ban.success', params: { sender: 'QQ|284719305' } },
  ]"
/>

### `admin unban`

<CommandUsage usage="admin unban <user>" :params="['user=带平台前缀的用户完整 ID']" permission="admin" :aliases="['unban']" />

此命令用于解除对用户的封禁。

<ChatExample
  :messages="[
    { role: 'user', text: '~admin unban QQ|284719305' },
    { role: 'bot', key: 'core.message.admin.unban.success', params: { sender: 'QQ|284719305' } },
  ]"
/>

### `admin ban list`

<CommandUsage usage="admin ban list" permission="admin" :aliases="['ban list']" />

此命令列出当前场景被封禁的用户。名单按用户记录，展示时展开为该用户绑定的平台账号。

<ChatExample
  :messages="[
    { role: 'user', text: '~admin ban list' },
    {
      role: 'bot',
      lines: [
        { key: 'core.message.admin.ban.list' },
        'QQ|284719305',
      ],
    },
  ]"
/>

## 退出群聊

### `admin leave`

<CommandUsage usage="admin leave" permission="admin" platforms="QQ 群聊" :aliases="['leave', 'dismiss']" />

使机器人退出当前 QQ 群聊。<DocHint kind="limit" label="适用平台" text="仅在 QQ 群聊场景中可用。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~admin leave' },
    {
      role: 'bot',
      lines: [
        { key: 'core.message.confirm' },
        { key: 'core.message.admin.leave.confirm' },
      ],
      hint: { kind: 'rule', label: '二次确认', text: '执行前必须确认，回复“是”后机器人退出群聊。' },
    },
    { role: 'user', text: '是' },
    { role: 'bot', key: 'core.message.admin.leave.success' },
  ]"
/>
