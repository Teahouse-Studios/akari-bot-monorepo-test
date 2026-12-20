# exchange-rate

按当日汇率换算货币金额，返回换算结果与当前日期。除执行命令外，直接发送“金额 源货币 兑 目标货币”格式的消息也可以触发换算。

## 命令

### `exchange-rate`

<CommandUsage usage="exchange-rate <base> <target>" :params="['base=金额与源货币代码，金额可省略', 'target=目标货币代码']" permission="public" :aliases="['exchange_rate', 'exchangerate', 'exchange', 'excr']" />

此命令用于按当日汇率换算货币金额。 <DocHint label="参数规则" kind="rule" text="省略金额时按 1 计算。此命令截取 `<base>` 末尾 3 位作为源货币代码，并自动转为大写。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~exchange-rate 100USD CNY' },
    { role: 'bot', key: 'exchange_rate.message', params: { amount: 100, base: 'USD', exchange_rate: '724.50', target: 'CNY', time: '2026-12-20' } },
    { role: 'divider', text: '异常输入' },
    { role: 'user', text: '~exchange-rate 0USD CNY' },
    {
      role: 'bot',
      key: 'exchange_rate.message.invalid.non_positive',
      hint: { label: '其他错误', kind: 'detail', text: '金额不是有效数字时返回无效金额提示，源货币或目标货币不受支持时会在提示中列出对应的货币代码。' },
    },
  ]"
/>

## 正则触发

直接发送“金额 源货币 兑 目标货币”格式的文本即可触发换算，金额可以省略并按 1 计算。 <DocHint label="匹配细节" kind="rule" text="兑换词支持“兑”“换”“兌”“換”，各部分之间的空格可以省略。\n源货币与目标货币相同时机器人会直接忽略，此类换算建议直接心算。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '100 usd 兑 cny' },
    { role: 'bot', key: 'exchange_rate.message', params: { amount: 100, base: 'USD', exchange_rate: '724.50', target: 'CNY', time: '2026-12-20' } },
  ]"
/>
