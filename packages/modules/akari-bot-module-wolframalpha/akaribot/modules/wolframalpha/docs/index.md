# wolframalpha

此模块用于将问题或公式提交至 WolframAlpha，以结果图片或简短文本返回解答。返回结果采用公制单位。

## 命令

### `wolframalpha`

<CommandUsage usage="wolframalpha <query>" :params="['query=要检索的问题或公式']" permission="public" :aliases="['wolfram', 'wa']" />

此命令用于将问题或公式提交至 WolframAlpha，以结果图片形式返回解答。<DocHint label="敏感拦截" kind="limit" text="查询涉及 IP 地址、地理位置或身份等敏感内容时直接拦截并返回彩蛋回复。" />

### `wolframalpha ask`

<CommandUsage usage="wolframalpha ask <question>" :params="['question=需要以简短文本回答的问题']" permission="public" :aliases="['wolfram ask', 'wa ask']" />

此命令用于将问题提交至 WolframAlpha，以简短文本形式返回解答。<DocHint label="异常处理" kind="detail"><CommandInline command="wolframalpha" /> 与此命令共用敏感查询拦截与无法理解问题时的提示逻辑。</DocHint>

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wolframalpha ask distance from Earth to Moon' },
    { role: 'bot', text: 'about 384400 km' },
    { role: 'divider', text: '无法理解问题' },
    { role: 'user', text: '~wolframalpha ask 随便写一段无法解析的提问' },
    {
      role: 'bot',
      key: 'wolframalpha.message.incomprehensible',
      hint: { label: '语言建议', kind: 'tip', text: 'WolframAlpha 无法理解问题时提示改用英语提问。' },
    },
  ]"
/>
