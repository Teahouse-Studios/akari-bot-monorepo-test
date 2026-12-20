# convert

换算常见物理量单位，涵盖长度、质量、面积、体积、速度与温度等量纲，回复中同时列出原始值与换算结果。

## 命令

### `convert`

<CommandUsage usage="convert <from_val> <to_unit>" :params="['from_val=带单位的数值，如 100km', 'to_unit=目标单位，如 m']" permission="public" :aliases="['conv', 'unit']" />

将带单位的数值换算为目标单位。 <DocHint label="参数写法" kind="rule" text="`<from_val>` 的数值与单位需要连写（例如 `100km`），`<to_unit>` 仅填写目标单位。" /> <DocHint label="大小写" kind="rule" text="表达式与单位名称均区分大小写，例如 `mm`（毫米）与 `Mm`（兆米）不同。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~convert 1h min' },
    { role: 'bot', text: '1 h = 60 min' },
    { role: 'user', text: '~convert 10kg m' },
    { role: 'bot', key: 'convert.message.invalid', hint: { label: '失败统一提示', kind: 'detail', text: '表达式无法解析、量纲不匹配或单位无法识别时，此命令统一返回换算失败的提示。' } },
  ]"
/>
