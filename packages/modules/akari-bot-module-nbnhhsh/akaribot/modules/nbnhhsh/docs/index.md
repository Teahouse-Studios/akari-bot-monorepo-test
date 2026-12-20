# nbnhhsh

此模块用于查询文本中拼音首字母缩写的含义，返回词库收录的释义或候选猜测，适用于查询“yyds”或“xswl”等网络缩写。

## 命令

### `nbnhhsh`

<CommandUsage usage="nbnhhsh <term>" :params="['term=含有拼音首字母缩写的文本']" permission="public" />

此命令用于查询文本中拼音首字母缩写的含义，回复以输入文本的小写形式开头并列出释义或候选猜测。<DocHint label="内容安全" kind="limit" text="释义在发送前经过内容安全检查，不合规内容会被替换为 `[REDACTED:原因]`。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~nbnhhsh u1s1' },
    {
      role: 'bot',
      lines: ['u1s1', '有一说一'],
      hint: { label: '多条释义', kind: 'detail', text: '词库返回明确释义时，以顿号分隔各条释义。' },
    },
    { role: 'divider', text: '候选猜测与无结果' },
    { role: 'user', text: '~nbnhhsh yyds' },
    {
      role: 'bot',
      lines: [
        'yyds',
        { key: 'nbnhhsh.message.guess', params: { term: '永远的神、永远单身' } },
      ],
      hint: { label: '猜测格式', kind: 'detail', text: '词库仅返回候选猜测时以“有可能是：”开头，并以顿号分隔各条候选。' },
    },
    { role: 'user', text: '~nbnhhsh zzzqqq' },
    { role: 'bot', key: 'nbnhhsh.message.not_found' },
  ]"
/>
