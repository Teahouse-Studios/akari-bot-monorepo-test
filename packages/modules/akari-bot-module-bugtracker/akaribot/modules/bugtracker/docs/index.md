# bugtracker

此模块可以按漏洞编号查询 Mojira（Mojang 漏洞追踪器）中的记录，并返回详情、原文链接与页面截图。 <DocHint label="返回内容" kind="detail" text="查询结果包含标题、类型、状态、项目、优先级、解决结果与关联版本，简体中文会话还会附带 spx 社区翻译。" />

## 命令

### `bugtracker`

<CommandUsage usage="bugtracker <mojiraid>" :params="['mojiraid=Mojira 漏洞编号，含项目前缀']" permission="public" :aliases="['bug']" />

此命令用于查询漏洞编号对应的记录。 <DocHint label="编号格式" kind="rule" text="`<mojiraid>` 的格式必须为 `<项目前缀>-<数字>`，例如 `MCPE-123456`。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~bugtracker MCPE-123456' },
    {
      role: 'bot',
      lines: [
        '[MCPE-123456] Large Mouse Input Lag.',
        { key: 'bugtracker.message.field.type_status', params: { type: 'Bug', status: 'Resolved' } },
        { key: 'bugtracker.message.field.resolution', params: { resolution: 'Duplicate' } },
        '![漏洞页面截图](bugtracker-example.webp)',
      ],
    },
    { role: 'divider', text: '异常分支' },
    { role: 'user', text: '~bugtracker 123456' },
    {
      role: 'bot',
      key: 'bugtracker.message.invalid_mojira_id',
      hint: { label: '其他错误', kind: 'detail', text: '若项目或漏洞不存在，或者漏洞处于隐私状态，机器人会返回获取失败的提示。\n若 Mojira 接口返回服务器错误，机器人会提示稍后重试。' },
    },
  ]"
/>

## 正则触发

消息以漏洞编号或 Mojira 链接开头时，机器人会自动查询对应记录。 <DocHint label="支持前缀" kind="rule" text="支持识别的项目前缀为 `BDS`、`MCPE`、`MCD`、`MCL`、`MCLG`、`REALMS`、`MC`、`WEB`，不区分大小写。" /> <DocHint label="处理上限" kind="limit" text="单条消息最多处理前 5 个匹配项。" />

此规则支持以下输入形式：

- 纯编号，例如 `MCPE-123456`。
- 方括号包裹的编号，例如 `[MCPE-123456]`。
- 完整链接，例如 `https://bugs.mojang.com/browse/MCPE/issues/MCPE-123456`。
