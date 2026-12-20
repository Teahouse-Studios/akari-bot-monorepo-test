---
order: 21
---

# setup

查看与修改机器人的各项偏好设置。

模块命令按作用域分为**场景域**<DocHint kind="rule" label="作用域" text="影响当前群聊或频道的所有成员，修改操作通常需要场景管理员权限。" />与**个人域**<DocHint kind="rule" label="作用域" text="仅影响你本人，所有用户均可自行调整。" />。

发送 <CommandInline command="setup list" /> 可以查看当前全部设置项与可修改入口。

## 个人域设置

### `setup typing`

<CommandUsage usage="setup typing (true|false)" :params="['true|false=启用或停用输入状态提示']" permission="public" :aliases="['toggle typing']" />

设置“正在输入”状态提示开关。<DocHint kind="detail" label="默认状态" text="保存在个人域，默认处于启用状态。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~setup typing false' },
    { role: 'bot', key: 'core.message.setup.typing.disable', hint: { kind: 'detail', label: '个人域', text: '仅影响发送者本人，其他成员的输入提示状态不受改变。' } },
  ]"
/>

### `setup check`

<CommandUsage usage="setup check (true|false)" :params="['true|false=启用或停用命令拼写检查']" permission="public" :aliases="['toggle check']" />

设置命令拼写检查开关。<DocHint kind="detail" label="默认状态" text="保存在个人域，默认处于启用状态。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~setup check false' },
    { role: 'bot', key: 'core.message.setup.check.disable' },
  ]"
/>

### `setup markdown`

<CommandUsage usage="setup markdown (true|false)" :params="['true|false=启用或停用 Markdown 渲染']" permission="public" :aliases="['toggle markdown']" />

设置 Markdown 渲染开关。<DocHint kind="detail" label="域" text="保存在个人域。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~setup markdown true' },
    { role: 'bot', key: 'core.message.setup.markdown.unsupported', hint: { kind: 'limit', label: '平台不支持', text: '当前平台不支持 Markdown 时，机器人会返回此提示并保留原有设置。' } },
  ]"
/>

### `setup dark`

<CommandUsage usage="setup dark (true|false)" :params="['true|false=启用或停用深色模式']" permission="public" :aliases="['toggle dark']" />

设置深色模式开关。<DocHint kind="detail" label="域" text="保存在个人域。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~setup dark true' },
    { role: 'bot', key: 'core.message.setup.dark.enable' },
  ]"
/>

## 场景域设置

### `setup list`

<CommandUsage :usage="['setup list', 'setup list target', 'setup list sender']" permission="public" :aliases="['toggle list']" />

展示设置面板。<DocHint kind="rule" label="可见范围" text="省略域参数时同时列出场景域与个人域。\n场景域的修改入口仅向场景管理员显示，个人域向所有用户开放。" />

<ChatExample
  scope="qq.group"
  :messages="[
    { role: 'user', text: '~setup list' },
    {
      role: 'bot',
      lines: [
        { key: 'core.message.setup.list.target' },
        {
          parts: [
            { key: 'core.message.setup.list.row', params: { name: { key: 'core.message.setup.list.item.locale' }, value: { key: 'language' } } },
            ' ',
            { key: 'core.message.setup.list.action.modify' },
            '（~setup locale zh_cn）',
          ],
        },
        {
          parts: [
            { key: 'core.message.setup.list.row', params: { name: { key: 'core.message.setup.list.item.mute' }, value: { key: 'core.message.setup.list.value.off' } } },
            ' ',
            { key: 'core.message.setup.list.action.on' },
            '（~mute）',
          ],
        },
      ],
    },
  ]"
/>

### `setup prefix list`

<CommandUsage usage="setup prefix list" permission="public" :aliases="['prefix list', 'toggle prefix list']" />

列出默认命令前缀与当前场景的自定义前缀。

<ChatExample
  :messages="[
    { role: 'user', text: '~setup prefix list' },
    {
      role: 'bot',
      lines: [
        { key: 'core.message.setup.prefix.list.default', params: { prefixes: '~, ～' } },
        { key: 'core.message.setup.prefix.list.custom.none' },
      ],
    },
  ]"
/>

### `setup prefix add`

<CommandUsage usage="setup prefix add <prefix>" :params="['prefix=要添加的命令前缀']" permission="admin" :aliases="['prefix add', 'toggle prefix add']" />

为当前场景添加命令前缀。

<ChatExample
  :messages="[
    { role: 'user', text: '~setup prefix add !' },
    { role: 'bot', key: 'core.message.setup.prefix.add.success', params: { prefix: '!' } },
    { role: 'user', text: '~setup prefix add !' },
    { role: 'bot', key: 'core.message.setup.prefix.add.already', hint: { kind: 'rule', label: '重复检查', text: '前缀已存在于自定义前缀列表中时，机器人会返回此重复提示。' } },
  ]"
/>

### `setup prefix remove`

<CommandUsage usage="setup prefix remove <prefix>" :params="['prefix=要移除的命令前缀']" permission="admin" :aliases="['prefix remove', 'toggle prefix remove']" />

移除当前场景的命令前缀。

<ChatExample
  :messages="[
    { role: 'user', text: '~setup prefix remove !' },
    { role: 'bot', key: 'core.message.setup.prefix.remove.success', params: { prefix: '!' } },
    { role: 'user', text: '~setup prefix remove ?' },
    { role: 'bot', key: 'core.message.setup.prefix.remove.not_found', hint: { kind: 'detail', label: '未找到', text: '自定义前缀列表中缺少该前缀时返回此提示。' } },
  ]"
/>

### `setup prefix reset`

<CommandUsage usage="setup prefix reset" permission="admin" :aliases="['prefix reset', 'toggle prefix reset']" />

清空当前场景的自定义命令前缀列表。

<ChatExample
  :messages="[
    { role: 'user', text: '~setup prefix reset' },
    { role: 'bot', key: 'core.message.setup.prefix.reset' },
  ]"
/>

### `setup locale`

<CommandUsage :usage="['setup locale', 'setup locale [<lang>]']" :params="['lang=语言代码，如 zh_cn']" permission="public" :aliases="['locale', 'lang', 'toggle locale']" />

查询可用语言或设置当前场景的语言。<DocHint kind="rule" label="权限例外" text="省略语言代码时所有用户均可查询，指定语言代码修改场景语言时需要场景管理员权限。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~setup locale' },
    {
      role: 'bot',
      lines: [
        { key: 'core.message.setup.locale.prompt', params: { lang: { key: 'language' } } },
        { key: 'core.message.setup.locale.set.prompt', params: { cmd: '~setup locale ' } },
        { key: 'core.message.setup.locale.langlist', params: { langlist: '简体中文\n繁體中文\nEnglish\n日本語\n한국어' } },
      ],
      hint: { kind: 'detail', label: '翻译进度', text: '查询结果同时包含各语言的翻译进度。' },
    },
    { role: 'user', text: '~setup locale xx_yy' },
    { role: 'bot', key: 'core.message.setup.locale.set.invalid', hint: { kind: 'limit', label: '校验失败', text: '语言代码未包含在可用列表中时，机器人会返回提示信息并列出可选值。' } },
  ]"
/>

### `setup locale reload`

<CommandUsage usage="setup locale reload" permission="superuser" :aliases="['locale reload', 'lang reload', 'toggle locale reload']" />

重新加载语言文件。<DocHint kind="detail" label="失败处理" text="加载失败时列出出错的文件。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~setup locale reload' },
    { role: 'bot', key: 'message.success' },
  ]"
/>

### `setup alias list`

<CommandUsage usage="setup alias list [--legacy]" permission="public" :options="[{flag: '--legacy', desc: '强制使用文本模式'}]" :aliases="['alias list', 'toggle alias list']" />

列出场景自定义命令别名。<DocHint kind="detail" label="输出模式" text="默认渲染为图片表格，指定 `--legacy` 时以文本表格输出。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~setup alias list --legacy' },
    {
      role: 'bot',
      lines: [
        { key: 'core.message.alias.list' },
        'wk -> ~wiki',
      ],
      hint: { kind: 'tip', label: '文本回退', text: '指定 `--legacy` 时输出此文本表格。' },
    },
  ]"
/>

### `setup alias add`

<CommandUsage usage="setup alias add <alias> <command>" :params="['alias=自定义命令别名', 'command=替换文本，必须以命令前缀开头']" permission="admin" :aliases="['alias add', 'toggle alias add']" />

为当前场景添加命令别名。<DocHint kind="rule" label="格式要求" text="替换文本必须以命令前缀开头。\n别名与替换文本均必须包含占位符（写作 `${名称}`）之外的正文字符。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~setup alias add wk ~wiki' },
    { role: 'bot', key: 'core.message.alias.add.success', params: { alias: 'wk', command: '~wiki' } },
    { role: 'user', text: '~setup alias add wk ~help' },
    { role: 'bot', key: 'core.message.alias.add.already', params: { alias: 'wk' }, hint: { kind: 'limit', label: '校验失败', text: '格式不符合要求时返回错误提示，别名已存在时返回此重复提示。' } },
  ]"
/>

### `setup alias remove`

<CommandUsage usage="setup alias remove <alias>" :params="['alias=自定义命令别名']" permission="admin" :aliases="['alias remove', 'toggle alias remove']" />

移除当前场景的自定义命令别名。

<ChatExample
  :messages="[
    { role: 'user', text: '~setup alias remove wk' },
    { role: 'bot', key: 'core.message.alias.remove.success', params: { alias: 'wk' } },
  ]"
/>

### `setup alias reset`

<CommandUsage usage="setup alias reset" permission="admin" :aliases="['alias reset', 'toggle alias reset']" />

清空当前场景的自定义命令别名列表。

<ChatExample
  :messages="[
    { role: 'user', text: '~setup alias reset' },
    { role: 'bot', key: 'core.message.alias.reset.success' },
  ]"
/>

### `setup timeoffset`

<CommandUsage usage="setup timeoffset <offset>" :params="['offset=时区偏移，如 8、-5:30，reset 恢复默认值']" permission="admin" :aliases="['toggle timeoffset']" />

设置当前场景的时区偏移。<DocHint kind="rule" label="格式范围" text="支持 `8`、`-5:30` 等格式，总偏移取值范围为 -12 到 +14 小时，分钟小于 60。" />

<ChatExample
  scope="qq.group"
  :messages="[
    { role: 'user', text: '~setup timeoffset 8' },
    { role: 'bot', key: 'core.message.setup.timeoffset.success', params: { offset: '+8' }, hint: { kind: 'detail', label: '规范化', text: '偏移值写入时统一规范化为 `+8`、`-5:30` 形式。' } },
    { role: 'user', text: '~setup timeoffset reset' },
    { role: 'bot', key: 'core.message.setup.timeoffset.reset', hint: { kind: 'detail', label: '重置', text: '传入 `reset` 时清除场景偏移并恢复默认值。' } },
  ]"
/>

### `setup timezone`

<CommandUsage usage="setup timezone <offset>" :params="['offset=显示时区偏移，如 8、-5:30，reset 跟随场景时区']" permission="public" :aliases="['toggle timezone']" />

设置个人显示时区偏移。<DocHint kind="detail" label="覆盖关系">该设置覆盖场景时区，格式与 <CommandInline command="setup timeoffset" /> 一致。传入 `reset` 时清除个人偏移，恢复为跟随场景时区。</DocHint>

<ChatExample
  scope="qq.group"
  :messages="[
    { role: 'user', text: '~setup timezone +3' },
    { role: 'bot', key: 'core.message.setup.timezone.success', params: { offset: '+3' } },
    { role: 'user', text: '~setup timezone reset' },
    { role: 'bot', key: 'core.message.setup.timezone.reset' },
  ]"
/>

### `setup cooldown`

<CommandUsage usage="setup cooldown <cd> [-m <module>]" :params="['cd=正整数冷却秒数，或 off / 0 / reset', 'module=单独指定的模块名称或别名']" :options="[{flag: '-m <module>', desc: '仅针对指定模块设置或重置冷却'}]" permission="admin" :aliases="['toggle cooldown']" />

设置场景全局命令冷却秒数，或为单个模块单独设置冷却覆盖。<DocHint kind="rule" label="取值规则" text="传入正整数时设置冷却秒数。\n传入 `reset` 时重置模块冷却覆盖，省略 `-m` 时重置全部模块的单独冷却设置。" />

<ChatExample
  scope="qq.group"
  :messages="[
    { role: 'user', text: '~setup cooldown 5' },
    { role: 'bot', key: 'core.message.setup.cooldown.success', params: { time: 5 } },
    { role: 'user', text: '~setup cooldown 30 -m wordle' },
    { role: 'bot', key: 'core.message.setup.cooldown.command.success', params: { module: 'wordle', time: 30 } },
    { role: 'user', text: '~setup cooldown off' },
    { role: 'bot', key: 'core.message.setup.cooldown.off', hints: [{ kind: 'detail', label: '停用方式', text: '传入 `off` 或 `0` 停用冷却。' }, { kind: 'detail', label: '模块覆盖', text: '配合 `-m` 时会覆盖并停用该模块的内置冷却。' }] },
    { role: 'user', text: '~setup cooldown reset' },
    { role: 'bot', key: 'core.message.setup.cooldown.command.reset_all' },
  ]"
/>

### `setup invalid-module-prompt`

<CommandUsage usage="setup invalid-module-prompt (true|false)" :params="['true|false=启用或停用未知模块提示']" permission="admin" :aliases="['toggle invalid-module-prompt']" />

设置未知模块提示信息的开关。

<ChatExample
  :messages="[
    { role: 'user', text: '~setup invalid-module-prompt false' },
    { role: 'bot', key: 'core.message.setup.invalid-module-prompt.disable' },
  ]"
/>

### `setup sign`

<CommandUsage usage="setup sign (true|false)" :params="['true|false=启用或停用签到功能']" permission="admin" :aliases="['toggle sign']" />

设置场景的签到开关。<DocHint kind="limit" label="注册条件" text="仅在 `enable_petal` 为 `true` 时注册。\n默认处于启用状态，`petal` 模块的签到命令会读取此设置。" />

### `setup emote`

<CommandUsage usage="setup emote (true|false)" :params="['true|false=启用或停用表情展示']" permission="admin" :aliases="['toggle emote']" />

设置场景的表情开关。<DocHint kind="limit" label="注册条件" text="仅在 `use_emote` 为 `true` 时注册。" />

## 数据键

`setup` 与 `set` 写入的键存储在 Union 的 JSON 列中：

| 域 | 键 | 用途 |
| --- | --- | --- |
| 场景 | `command_prefix` | 自定义命令前缀 |
| 场景 | `command_alias` | 自定义命令别名 |
| 场景 | `cooldown_time` | 命令冷却秒数 |
| 场景 | `command_cooldowns` | 按模块单独设置的命令冷却秒数覆盖 |
| 场景 | `timezone_offset` | 时区偏移 |
| 场景 | `invalid_module_prompt` | 未知模块提示开关 |
| 场景 | `use_emote` | 表情开关 |
| 场景 | `petal_sign` | 签到开关 |
| 个人 | `typing_prompt` | 输入状态提示 |
| 个人 | `typo_check` | 拼写检查 |
| 个人 | `use_markdown` | Markdown 渲染 |
| 个人 | `dark_mode` | 深色模式 |
| 个人 | `timezone_offset` | 显示时区偏移 |
