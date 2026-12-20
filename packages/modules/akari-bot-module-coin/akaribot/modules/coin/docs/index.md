# coin

抛掷 1 枚或多枚硬币，结果可能为正面、反面或立起，各结果概率由管理员配置。

## 命令

### `coin`

<CommandUsage usage="coin [<amount>]" :params="['amount=抛掷的硬币枚数，省略时为 1']" permission="public" />

此命令用于抛掷指定枚数的硬币。 <DocHint label="数量限制" kind="limit" text="单次抛掷上限由管理员配置。`amount` 大于上限时返回超出数量上限的提示。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~coin' },
    { role: 'bot', parts: [{ key: 'coin.message.single.prompt' }, { key: 'coin.message.single.head' }], hint: { label: '单枚结果', kind: 'detail', text: '仅抛掷 1 枚时直接返回结果。极小概率会出现硬币立起，遇到时建议自行决定。' } },
    { role: 'user', text: '~coin 3' },
    {
      role: 'bot',
      lines: [{ key: 'coin.message.mix.prompt', params: { count: 3 } }, { parts: [{ key: 'coin.message.mix.head_and_tail', params: { head: 2, tail: 1 } }, { key: 'message.end' }] }],
      hint: { label: '多枚统计', kind: 'detail', text: '全部结果相同时返回总枚数与该结果，出现多种结果时分别统计正面、反面与立起的数量。' },
    },
    { role: 'divider', text: '异常数量' },
    { role: 'user', text: '~coin 0' },
    { role: 'bot', key: 'coin.message.nocoin', hint: { label: '负数输入', kind: 'detail', text: '`amount` 小于 `0` 时返回硬币数量无效的提示。' } },
  ]"
/>
