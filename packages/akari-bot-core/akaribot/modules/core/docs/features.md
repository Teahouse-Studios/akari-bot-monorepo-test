---
order: 60
---

# features

查看当前会话的能力标志，并与主动获取的同场景会话对照。仅限超级用户执行。

## 命令

### `features`

<CommandUsage usage="features" permission="superuser" />

逐项列出当前会话的能力标志，并与主动获取的同场景会话对照，差异项以 `*` 标记。<DocHint kind="detail" label="获取失败" text="主动获取失败时，主动会话列展示为未知。" /><DocHint kind="detail" label="字段定义">各字段定义来自 `Features`，参见[适配器开发](../../../core/docs/adapter-development.md)。</DocHint>

<ChatExample
  :messages="[
    { role: 'user', text: '~features' },
    {
      role: 'bot',
      lines: [
        { key: 'core.message.features.prompt', params: { target: 'QQ|Group' } },
        { parts: ['support_image: ', { key: 'message.yes' }, ' / ', { key: 'message.yes' }] },
        { parts: ['support_audio: ', { key: 'message.no' }, ' / ', { key: 'message.no' }] },
      ],
    },
  ]"
/>
