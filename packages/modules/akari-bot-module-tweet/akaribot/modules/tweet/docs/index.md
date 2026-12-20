# tweet

此模块可以根据推文 ID 或消息中的推文链接获取推文内容，渲染为摘要图片并附带原推文链接。

## 命令

### `tweet`

<CommandUsage usage="tweet <tweet>" :params="['tweet=推文 ID，纯数字']" permission="public" :aliases="['x']" />

此命令用于根据纯数字推文 ID 发送摘要图片，并在随后附带原推文链接。<DocHint label="链接自动识别" kind="tip" text="消息中包含 `twitter.com/<用户>/status/<推文 ID>` 或 `x.com/<用户>/status/<推文 ID>`（兼容 `http://`、`https://` 与 `www.` 前缀）时也会自动解析，返回内容与此命令一致，且跳过“正在输入”状态。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~tweet 20' },
    {
      role: 'bot',
      lines: [
        '![推文截图](tweet-example.png)',
        'https://x.com/jack/status/20',
      ],
    },
    { role: 'divider', text: '无法访问' },
    { role: 'user', text: '~tweet 999999999999999999' },
    {
      role: 'bot',
      key: 'tweet.message.not_found',
      hint: { label: '失败条件', kind: 'detail', text: '推文不存在或访问受限时返回此提示。' },
    },
  ]"
/>
