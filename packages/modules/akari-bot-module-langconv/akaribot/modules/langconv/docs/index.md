# langconv

此模块用于在简体中文、繁体中文（香港）与繁体中文（台湾）之间转换文本。

## 命令

### `langconv`

<CommandUsage usage="langconv <language> <content>" :params="['language=目标语言，如 zh-tw', 'content=待转换文本']" permission="public" :aliases="['lc']" />

此命令用于将文本转换为指定的目标语言，转换结果直接作为消息正文返回。<DocHint label="语言代码格式" kind="rule" text="支持 `zh-cn`（简体中文）、`zh-hk`（繁体中文，香港）与 `zh-tw`（繁体中文，台湾）。\n仅传入 `cn`、`hk` 或 `tw` 时自动补全 `zh-` 前缀。\n地区后缀不区分大小写，使用完整写法时 `zh` 前缀必须为小写，分隔符可使用 `-` 或 `_`。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~langconv zh-tw 这个软件很好用' },
    { role: 'bot', text: '這個軟體很好用' },
    { role: 'divider', text: '简写与格式校验' },
    { role: 'user', text: '~langconv HK 欢迎使用机器人' },
    {
      role: 'bot',
      text: '歡迎使用機器人',
      hint: { label: '自动补全', kind: 'detail', text: '省略 `zh-` 前缀且地区后缀大写时仍可正常转换。' },
    },
    { role: 'user', text: '~langconv ZH-TW 你好' },
    {
      role: 'bot',
      key: 'langconv.message.unsupported_language',
      hint: { label: '失败条件', kind: 'limit', text: '语言超出支持范围，或 `zh` 前缀包含大写字母时返回此提示。' },
    },
  ]"
/>
