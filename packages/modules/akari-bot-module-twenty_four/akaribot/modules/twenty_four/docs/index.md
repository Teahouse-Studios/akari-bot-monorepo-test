# twenty-four

此模块用于运行二十四点算术游戏，并支持算式求解。对局中机器人会随机生成 4 个取值范围为 1 到 13 的整数，你需要通过加、减、乘、除与括号使计算结果为 24。

你也可以指定 4 个整数，由机器人列出全部解，或在无解时返回提示。

## 命令

### `twenty-four`

<CommandUsage usage="twenty-four" permission="public" :aliases="['twenty_four', 'twentyfour', '24']" />

此命令用于开始新游戏，随机生成 4 个取值范围为 1 到 13 的整数并等待作答。<DocHint label="对局限制" kind="limit" text="当前会话已有运行中的对局时提示先结束对局。\n对局按会话隔离，1 小时后过期，服务重启会中断当前对局。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~twenty-four' },
    {
      role: 'bot',
      key: 'twenty_four.message',
      params: { numbers: '(3, 8, 3, 1)' },
      hint: { label: '作答规则', kind: 'rule', text: '4 个数字均必须且仅可使用 1 次，仅允许四则运算与括号。\n表达式无效或数字不符时返回错误提示。' },
    },
    { role: 'user', text: '3*(8+1)-3' },
    {
      role: 'bot',
      key: 'twenty_four.message.correct',
      hint: { label: '花瓣奖惩', kind: 'detail', text: '实例启用花瓣系统时，答对或正确回答无解奖励 1 花瓣，有解却答无解扣除 1 花瓣并附一组解。' },
    },
    { role: 'divider', text: '回答“无解”' },
    { role: 'user', text: '无解' },
    {
      role: 'bot',
      key: 'twenty_four.message.incorrect.have_solution',
      params: { solution: '3*(8+1)-3' },
      hint: { label: '可接受写法', kind: 'detail', text: '支持回复“无解”“無解”“none”“n/a”“na”或“n.a.”（英文不区分大小写）。' },
    },
  ]"
/>

### `twenty-four stop`

<CommandUsage usage="twenty-four stop" permission="public" :aliases="['twenty_four stop', 'twentyfour stop', '24 stop']" />

此命令用于结束当前对局。当前会话无运行中的对局时，机器人会返回停止失败的提示。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~twenty-four stop' },
    { role: 'bot', key: 'game.message.stop' },
  ]"
/>

### `twenty-four solve`

<CommandUsage usage="twenty-four solve <num1> <num2> <num3> <num4>" :params="['num1=第一个数，取值 1 到 13', 'num2=第二个数，取值 1 到 13', 'num3=第三个数，取值 1 到 13', 'num4=第四个数，取值 1 到 13']" permission="public" :aliases="['twenty_four solve', 'twentyfour solve', '24 solve']" />

此命令用于列出指定 4 个整数（取值范围为 1 到 13）的全部解。<DocHint label="花瓣费用" kind="limit" text="实例启用花瓣系统时，非超级用户执行会扣除 4 花瓣，余额不足时终止。" /><DocHint label="对局冲突" kind="limit" text="存在运行中的对局时拒绝执行并提示先结束对局。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~twenty-four solve 1 5 5 5' },
    {
      role: 'bot',
      lines: [
        { key: 'twenty_four.message.solve.prompt', params: { numbers: '(1, 5, 5, 5)' } },
        '5*(5-1/5)',
      ],
    },
    { role: 'divider', text: '无解与参数越界' },
    { role: 'user', text: '~twenty-four solve 1 1 1 1' },
    { role: 'bot', key: 'twenty_four.message.solve.no_solution', params: { numbers: '(1, 1, 1, 1)' } },
    { role: 'user', text: '~twenty-four solve 1 2 3 14' },
    { role: 'bot', key: 'twenty_four.message.solve.invalid' },
  ]"
/>
