# ai

此模块可以调用大语言模型完成多轮对话、网页检索与图片生成，调用费用按模型单价换算为花瓣后扣除。 <DocHint label="可用条件" kind="limit" text="可用的模型与图片生成服务由管理员配置。\n未配置可用模型时，执行相关命令会提示模型无效或无可用模型。" />

## 命令

### `ai`

<CommandUsage :usage="['ai', 'ai [<prompt>] [--ctx <turn_id>] [--llm <llm>] [--no-tools]']" :params="['prompt=发给大语言模型的提问', 'turn_id=要延续的对话轮次 ID', 'llm=要使用的大语言模型']" permission="public" :options="[{flag: '--ctx', desc: '指定要延续的对话轮次 ID。'}, {flag: '--llm', desc: '指定使用的大语言模型。'}, {flag: '--no-tools', desc: '禁止大语言模型调用工具。'}]" />

此命令用于与大语言模型对话，省略提问时机器人会等待下一条消息作为提问。 <DocHint label="冷却与免扣" kind="rule" text="非超级用户的 2 次调用间隔不少于 10 秒。\n超级用户免除花瓣扣除，无调用冷却限制。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~ai 帮我总结今天的新闻' },
    {
      role: 'bot',
      lines: [
        '以下为今日主要新闻摘要……',
        { key: 'ai.message.context.id', params: { turn_id: 'a7c3f1' } },
        { key: 'ai.message.context.hint.reply', params: { expiry: 15, cmd: '~ai --ctx a7c3f1' } },
      ],
      hint: { label: '上下文窗口', kind: 'detail', text: '每条回复末尾附带轮次 ID 与续接命令，上下文窗口有效期为 900 秒。\n支持引用回复的会话也可直接引用该消息续接。' },
    },
    { role: 'user', text: '~ai --ctx a7c3f1 第二条展开讲讲' },
    { role: 'bot', lines: ['第二条新闻的具体进展如下……', { key: 'ai.message.context.id', params: { turn_id: 'b8e204' } }] },
  ]"
/>

### `ai llm list`

<CommandUsage usage="ai llm list [--price]" permission="public" :options="[{flag: '--price', desc: '同时显示具体价格信息。'}]" />

此命令用于查看支持的大语言模型列表。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~ai llm list --price' },
    {
      role: 'bot',
      lines: [
        { key: 'ai.message.llm.list' },
        '- gemini-2.5-flash',
        { key: 'ai.message.llm.list.billing.token', params: { input_price: 2, output_price: 8 } },
        { key: 'ai.message.llm.list.billing.token.cache', params: { cache_write_price: 0, cache_read_price: 0.5 } },
        { key: 'ai.message.llm.list.prompt', params: { cmd: '~ai llm set ' } },
      ],
    },
  ]"
/>

### `ai llm price`

<CommandUsage usage="ai llm price <llm>" :params="['llm=要查询价格的大语言模型']" permission="public" />

此命令用于查看指定大语言模型的花瓣价格。

### `ai llm set`

<CommandUsage usage="ai llm set <llm>" :params="['llm=要设为默认的大语言模型']" permission="admin" />

此命令用于设置当前场景默认的大语言模型。

### `ai llm instruct`

<CommandUsage usage="ai llm instruct [<instructions>]" :params="['instructions=自定义提示词内容']" permission="public" />

此命令用于设置大语言模型的自定义提示词。省略参数时清除已设置的内容。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~ai llm instruct 用简体中文回答' },
    { role: 'bot', key: 'ai.message.llm.instruct.set.success' },
    { role: 'user', text: '~ai llm instruct' },
    { role: 'bot', key: 'ai.message.llm.instruct.clear.success' },
  ]"
/>

### `ai llm persona`

<CommandUsage usage="ai llm persona (true|false)" :params="['true|false=启用或停用人格化']" permission="public" />

此命令用于设置是否启用人格化，效果因模型而异。 <DocHint label="注册条件" kind="rule" text="仅当人格提示词文件存在时才注册此命令。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~ai llm persona true' },
    { role: 'bot', key: 'ai.message.llm.persona.enable' },
  ]"
/>
