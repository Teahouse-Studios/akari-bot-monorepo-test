---
order: 43
---

# help

查看当前场景的可用模块清单，或查询某个模块的命令帮助。

## 帮助查询

### `help`

<CommandUsage :usage="['help [--legacy] [--img]', 'help <module> [--legacy] [--img]']" :params="['module=模块名或别名']" permission="public" :options="[{flag: '--legacy', desc: '强制使用文本模式'}, {flag: '--img', desc: '强制使用图片模式'}]" />

省略模块名称时列出当前场景的可用模块清单，指定模块名称时展示该模块的简介与命令模板。<DocHint kind="rule" label="可见范围" text="隐去 `hidden=True` 模块，不支持的模块标删除线。高权限命令对低权限用户隐藏。" />

<ChatExample
  scope="qq.group"
  :messages="[
    { role: 'user', text: '~help bind' },
    {
      role: 'bot',
      lines: [
        { key: 'core.help.bind.desc' },
        { parts: ['~bind self remove <user> - ', { key: 'core.help.bind.self.remove' }] },
        { parts: ['~bind token <code> - ', { key: 'core.help.bind.token' }] },
      ],
    },
  ]"
/>

## 输出样式

### Markdown 表格（QQBot）

平台支持 Markdown 扩展时，模块清单以表格呈现（QQBot 采用该样式）。<DocHint kind="tip" label="交互说明" text="示例中的表格为静态预览。\n实际消息中语言、版本与模块名称为可点击的操作文本，点击后自动填入对应的命令。" />

<ChatExample
  scope="qq.group"
  :messages="[
    { role: 'user', text: '~help' },
    {
      role: 'bot',
      markdown: true,
      lines: [
        { parts: ['| ', { key: 'bot_name' }, ' | ', { key: 'core.message.help.header.locale', params: { language: { key: 'language' } } }, ' | ', { key: 'core.message.help.header.version', params: { version: 'v0.1.1' } }, ' | ', { key: 'core.message.help.header.permission.admin' }, ' |'] },
        '| --- | --- | --- | --- |',
        { parts: ['| ', { key: 'core.message.help.table.base' }, ' | | | |'] },
        '| 🔓 help | 🔓 module | 🔓 admin | 🔓 bind |',
        { parts: ['| ', { key: 'core.message.help.table.external' }, ' | ', { key: 'core.message.help.table.legend.external.enabled' }, ' | ', { key: 'core.message.help.table.legend.external.disabled' }, ' | |'] },
        '| 🔓 wiki | 🔓 maimai | 🔓 ncmusic | 🔓 rss |',
        { parts: ['| ', { key: 'core.message.help.table.subscription' }, ' | ', { key: 'core.message.help.table.legend.subscription.enabled' }, ' | ', { key: 'core.message.help.table.legend.subscription.disabled' }, ' | |'] },
        '| 🔔 rss | 🔔 bilibili | 🔔 minecraft_news | |',
        '',
        { key: 'core.message.help.mdtable' },
      ],
    },
  ]"
/>

### 图片模块列表

当 Markdown 表格不可用、平台支持图片并且未强制启用文本模式时，模块清单渲染为图片。模块按基础、扩展、订阅分组，未启用的模块单独着色标注。

<ChatExample
  :image-width="720"
  :messages="[
    { role: 'user', text: '~help --img' },
    {
      role: 'bot',
      text: '![模块列表（示例数据）](help-modules.png)',
      hint: { label: '强制图片', kind: 'detail', text: '传入 `--img` 时跳过 Markdown 表格，强制以图片渲染模块列表。' },
    },
  ]"
/>

### 文本模式

Markdown 表格不可用、图片渲染失败或指定 `--legacy` 时，模块清单按分组输出为纯文本，模块之间使用 `|` 分隔。<DocHint kind="detail" label="回退顺序" text="指定 `--img` 时优先渲染图片，图片渲染不可用时回退至文本模式。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~help --legacy' },
    {
      role: 'bot',
      lines: [
        { key: 'core.message.help.legacy.base' },
        '🔓 help | 🔓 module | 🔓 admin | 🔓 bind',
        { key: 'core.message.help.legacy.external' },
        '🔓 wiki | 🔓 maimai | 🔓 ncmusic | 🔓 rss',
        { key: 'core.message.help.detail', params: { cmd: '~help ' } },
      ],
    },
  ]"
/>

模块顺序与启用状态读取自场景的 `modules` 列，基础模块始终显示为已启用。<DocHint kind="detail" label="启用方式">未启用的模块可通过清单按钮或 <CommandInline command="module enable <module>" /> 启用。</DocHint><DocHint kind="detail" label="文案来源" text="帮助取自 `I18N:key`，简介取自 `module(desc=...)`，存在 `docs/index.md` 时附带文档链接。" />
