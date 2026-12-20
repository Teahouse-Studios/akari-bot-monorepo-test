# dice

> “上帝不掷骰子。”——阿尔伯特·爱因斯坦
>
> 不过机器人会。所有掷骰结果均由随机数生成器计算得出，连续大失败时请勿迁怒机器人。

按表达式投掷骰子，并可按目标值（DC）判定成功或失败。支持标准骰、奖励骰、惩罚骰、FATE 骰（Fudge 骰），以及 World of Darkness 与 Double Cross 骰池。

## 命令

### `dice`

<CommandUsage :usage="['dice', 'dice <dices> [<dc>]']" :params="['dices=骰子投掷表达式', 'dc=判定成功的目标值']" permission="public" :aliases="['rd', 'roll']" />

按表达式投掷骰子，并可按目标值 `<dc>` 判定成功或失败。<DocHint label="无参数默认骰" kind="detail">未提供参数时投掷 1 枚当前会话的默认骰子。使用前需要先由管理员执行 <CommandInline command="dice set" /> 设置默认面数。</DocHint> 完整语法与输出标记参见[表达式详解](expressions.md)。

支持的表达式类型如下：

- `XdY`：标准骰，`D%` 等同于 `D100`。`XdYKn` 选取最高的 n 枚求和，`XdYQn` 选取最低的 n 枚求和。
- `n#表达式`：重复投掷 n 次。
- `nAvKzQwMy` 与 `nCvMy`：分别为 World of Darkness 骰池与 Double Cross 骰池。
- `B` 与 `P`：奖励骰与惩罚骰，以额外投掷的十位骰与 D100 的个位组成候选值，分别选取最小值与最大值。
- `F` 与 `nDF`：FATE 骰（Fudge 骰），每枚等概率产生 `-`、`0`、`+`，结果为点数总和。
- 数学运算与函数：支持加减乘除、括号，以及 `abs`、`sqrt`、`floor`、`factorial` 等数学函数。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~dice 2d6' },
    { role: 'bot', lines: [{ key: 'dice.message.output' }, '2d6=(2D6=[4+5]=9)=9'] },
    { role: 'divider', text: '重复投掷与 DC 判定' },
    { role: 'user', text: '~dice 3#2d6 8' },
    {
      role: 'bot',
      lines: [
        { key: 'dice.message.output' },
        { parts: ['2d6=(2D6=[4+5]=9)=9/8  ', { key: 'dice.message.dc.success' }] },
        { parts: ['2d6=(2D6=[2+3]=5)=5/8  ', { key: 'dice.message.dc.fail' }] },
        { parts: ['2d6=(2D6=[5+5]=10)=10/8  ', { key: 'dice.message.dc.success' }] },
        { key: 'dice.message.dc.check', params: { success: 2, failed: 1 } },
      ],
      hints: [
        { label: '结果汇总', kind: 'detail', text: '多次投掷且指定 DC 时，回复末尾会汇总成功与失败的次数。' },
        { label: '明细隐藏', kind: 'rule', text: '投掷次数与骰子项数的乘积低于管理员配置的明细上限时展示投掷明细，达到上限时仅展示每项结果。' },
      ],
    },
  ]"
/>

### `dice set`

<CommandUsage usage="dice set <sides>" :params="['sides=会话默认骰子的面数']" permission="admin" :aliases="['rd set', 'roll set']" />

设置当前会话的默认骰子面数。<DocHint label="取值规则" kind="rule" text="大于 1 的整数会保存为默认面数，传入 `0` 会清除设置，其他数值会返回面数无效的提示。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~dice set 20' },
    { role: 'bot', key: 'dice.message.set.success', params: { sides: 20 } },
    { role: 'divider', text: '清除默认面数' },
    { role: 'user', text: '~dice set 0' },
    { role: 'bot', key: 'dice.message.set.clear' },
  ]"
/>

### `dice rule`

<CommandUsage usage="dice rule (forward|reverse)" :params="['forward|reverse=DC 判定方向，forward 为正向，reverse 为反向']" permission="admin" :aliases="['rd rule', 'roll rule']" />

切换当前会话的 DC 判定方向。<DocHint label="默认规则" kind="detail" text="默认规则为 `forward`，投掷结果大于或等于 DC 判定为成功。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~dice rule reverse' },
    {
      role: 'bot',
      key: 'dice.message.rule.reverse',
      hint: { label: '反向判定', kind: 'rule', text: '规则为 `reverse` 时，投掷结果小于或等于 DC 判定为成功。' },
    },
  ]"
/>
