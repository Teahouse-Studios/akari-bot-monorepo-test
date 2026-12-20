# emojimix

此模块用于将 2 个 Emoji 合成为一张 Emoji Kitchen 图片，支持随机组合，也可以查询支持的 Emoji 列表。

## 命令

### `emojimix`

<CommandUsage :usage="['emojimix', 'emojimix <emoji1> [<emoji2>]']" :params="['emoji1=参与合成的第一个 Emoji', 'emoji2=可省略，参与合成的另一个 Emoji']" permission="public" />

此命令用于将 2 个 Emoji 合成为一张图片，第一行为 `+` 连接的 2 个 Emoji，下方为合成后的图片。 <DocHint label="参数写法" kind="rule" text="省略参数时随机选取一对可合成的 Emoji，仅提供 1 个参数时随机选取能够与它合成的 Emoji。\n提供 2 个参数时可用空格分隔、连写为 `emoji1+emoji2` 或直接连续输入 2 个 Emoji。\n每个参数为单个 Emoji，支持多码位 Emoji（例如带有肤色修饰的 Emoji）。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~emojimix 😀 😍' },
    { role: 'bot', lines: ['😀+😍', '![合成图](emojimix-example.png)'] },
    { role: 'divider', text: '异常分支' },
    { role: 'user', text: '~emojimix abc' },
    {
      role: 'bot',
      key: 'emojimix.message.invalid',
      hint: { label: '其他错误', kind: 'detail', text: '参数为 Emoji 但未收录在支持列表中时提示不受支持。\n2 个 Emoji 均受支持但无法组合时提示不支持该 Emoji 组合。' },
    },
  ]"
/>

### `emojimix list`

<CommandUsage usage="emojimix list [<emoji>]" :params="['emoji=要查询搭档的 Emoji']" permission="public" />

此命令用于列出全部支持的 Emoji，或查询可与指定 Emoji 组合的其他 Emoji。 <DocHint label="分批发送" kind="limit" text="结果超过 200 个 Emoji 时，机器人在 Discord 平台上按每 200 个一组分批发送，在其余平台合并为一条消息发送。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~emojimix list 😀' },
    {
      role: 'bot',
      parts: [{ key: 'emojimix.message.combine_supported', params: { emoji: '😀' } }, '😍🤣🥰😘😎🥳……'],
      hints: [
        { label: '省略参数', kind: 'detail', text: '省略参数时列出全部支持的 Emoji。' },
        { label: '未收录提示', kind: 'detail', text: '指定的 Emoji 未收录在支持列表中时提示该 Emoji 不受支持。' },
      ],
    },
  ]"
/>
