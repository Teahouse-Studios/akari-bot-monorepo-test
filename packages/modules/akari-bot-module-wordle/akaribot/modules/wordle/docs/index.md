# wordle

此模块用于运行 Wordle 猜词游戏。你需要猜测一个包含 5 个字母的英文单词，最多可以尝试 6 次。每次提交猜测后，机器人会按字母与位置提供绿、黄、灰 3 种颜色反馈。

## 命令

### `wordle`

<CommandUsage usage="wordle [--hard] [--trial]" permission="public" :options="[{flag: '--hard', desc: '使用困难模式。'}, {flag: '--trial', desc: '使用挑战模式。'}]" />

此命令用于开始新游戏。<DocHint label="模式选项" kind="rule" text="普通模式下会话内任意成员均可提交猜测。\n`--hard` 要求后续单词保留上回合绿色字母位置并满足黄色字母数量要求。\n`--trial` 仅接受发起者本人猜测，猜中可获花瓣奖励（前 3 次奖 2 枚，第 4 至 6 次奖 1 枚，叠加困难模式额外奖 1 枚）。\n2 个选项可同时使用。" />开局后在会话中直接发送 5 个字母的英文单词即可提交猜测（不区分大小写）。<DocHint label="冷却时间" kind="limit" text="非超级用户 2 次开局间隔至少 180 秒，对局结束或停止后重置。" /><DocHint label="对局状态" kind="limit" text="对局按会话隔离，1 小时后过期，服务重启会中断对局。" />

示例：

<ChatExample
  caption="答案 cigar，3 次猜中。图片为实际渲染结果。"
  :image-width="320"
  :messages="[
    { role: 'user', text: '~wordle' },
    {
      role: 'bot',
      lines: [
        '![棋盘](wordle-start-board.png)',
        '![键盘](wordle-start-keyboard.png)',
        { key: 'wordle.message.start' },
      ],
      hints: [
        { label: '词表范围', kind: 'detail', text: '答案从内置词表随机抽取，猜测单词必须在可提交词表中。' },
        { label: '开局拦截', kind: 'limit', text: '已有运行中对局或处于冷却时返回对应提示。' },
      ],
    },
    { role: 'user', text: 'crane' },
    {
      role: 'bot',
      lines: [
        '![棋盘](wordle-guess1-board.png)',
        '![键盘](wordle-guess1-keyboard.png)',
      ],
      hint: { label: '颜色判定', kind: 'rule', text: '绿色表示字母与位置均正确，黄色表示字母正确但位置错误，灰色表示目标不含该字母或匹配次数已用尽。' },
    },
    { role: 'user', text: 'shine' },
    {
      role: 'bot',
      lines: [
        '![棋盘](wordle-guess2-board.png)',
        '![键盘](wordle-guess2-keyboard.png)',
      ],
    },
    { role: 'user', text: 'cigar' },
    {
      role: 'bot',
      lines: [
        '![棋盘](wordle-guess3-board.png)',
        '![键盘](wordle-guess3-keyboard.png)',
        { key: 'wordle.message.finish.success', params: { attempt: 3 } },
      ],
      hint: { label: '未猜中结算', kind: 'detail', text: '6 次尝试均未猜中时，机器人会公布答案并附带剑桥词典链接。' },
    },
  ]"
/>

### `wordle stop`

<CommandUsage usage="wordle stop" permission="public" />

此命令用于结束当前对局，公布答案并附带剑桥词典链接。若当前会话不存在运行中的对局，此命令会返回停止失败的提示。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wordle stop' },
    {
      role: 'bot',
      parts: [
        { key: 'wordle.message.stop', params: { answer: 'cigar' } },
        '`https://dictionary.cambridge.org/dictionary/english/cigar`',
      ],
      hint: { label: '冷却重置', kind: 'detail', text: '执行停止命令后冷却时间同步重置。' },
    },
  ]"
/>
