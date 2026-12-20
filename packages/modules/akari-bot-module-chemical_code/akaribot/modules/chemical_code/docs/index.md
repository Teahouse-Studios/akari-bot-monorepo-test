# chemical-code

此模块用于生成化合物结构图供玩家猜测分子式。经典模式下玩家答错时，机器人按元素组成提供提示。玩家答对后，机器人按对局模式发放花瓣。

## 命令

### `chemical-code`

<CommandUsage :usage="['chemical-code', 'chemical-code <pcid>']" :params="['pcid=PubChem 化合物编号，0 为随机']" permission="public" :aliases="['chemical_code', 'cc', 'chemicalcode', 'ccode']" />

此命令用于以经典模式开始一局猜分子式游戏。 <DocHint label="奖励规则" kind="rule" text="未指定参数或传入 `0` 时随机出题，答对可获得 1 个花瓣。\n指定正整数 PubChem 化合物编号（CID）时按该编号出题，答对无花瓣奖励。" /> <DocHint label="异常提示" kind="detail" text="传入负数返回 ID 无效的提示，无有效化合物数据或请求超时返回获取题目失败的提示。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~chemical-code 962' },
    { role: 'bot', lines: [{ key: 'chemical_code.message.showid', params: { id: 962 } }, { key: 'chemical_code.message', params: { times: 2 } }, '![结构图](chemical-code-example.png)'] },
    { role: 'user', text: 'HO2' },
    {
      role: 'bot',
      key: 'chemical_code.message.incorrect.remind2',
      params: { elements: 'H、O' },
      hint: { label: '偏差提示', kind: 'detail', text: '仅含英文字母与数字的发言会被解析为分子式，并按偏差返回原子总数偏差过大、元素顺序不正确、缺少元素、元素数量不符或接近正确答案的提示。' },
    },
    { role: 'user', text: 'H2O' },
    { role: 'bot', key: 'chemical_code.message.correct' },
  ]"
/>

### `chemical-code captcha`

<CommandUsage usage="chemical-code captcha" permission="public" :aliases="['cca', 'chemical_captcha', 'chemicalcaptcha', 'ccaptcha']" />

此命令用于以验证码模式随机出题。 <DocHint label="模式规则" kind="rule" text="该模式仅接受 1 次作答。\n玩家答对可获得 2 个花瓣，答错时机器人直接结束对局并公布答案。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~chemical-code captcha' },
    { role: 'bot', key: 'chemical_code.message.captcha' },
    { role: 'user', text: 'H2O' },
    { role: 'bot', key: 'chemical_code.message.correct' },
  ]"
/>

### `chemical-code stop`

<CommandUsage usage="chemical-code stop" permission="public" />

此命令用于结束当前对局并公布答案。 <DocHint label="无对局时" kind="detail" text="若当前会话中无运行中的对局，机器人会返回当前无对局的提示。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~chemical-code stop' },
    { role: 'bot', key: 'chemical_code.stop.message', params: { answer: 'H2O' } },
  ]"
/>

## 对局规则

答案按分子式严格比对，区分大小写与元素顺序（除 C、H 外按字母表顺序排列，例如 `CHBrClF`）。出题消息中附带 PubChem CID。 <DocHint label="时限计算" kind="rule" text="经典模式在题目发送后开始计时，每 30 个原子计 1 分钟，最少为 2 分钟。\n超时后机器人自动结束对局并公布答案。" />

对局按会话隔离。 <DocHint label="并发限制" kind="limit" text="会话中已有运行中的对局时，再次出题会返回对局正在运行的提示。" /> <DocHint label="失效条件" kind="limit" text="1 小时内无活动时对局自动过期，服务重启后当前对局自动中断。" />
