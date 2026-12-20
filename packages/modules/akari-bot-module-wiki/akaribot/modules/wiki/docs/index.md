---
hero:
  image: /module-wiki/assets/mediawiki.svg
  alt: MediaWiki 标志
  tagline: 查询 MediaWiki 页面、模板与最近更改。
  fit: contain
  background: "#f8f9fa"
---

# wiki

此模块用于查询 MediaWiki 页面、模板与魔术字，并支持站点审核、日志监控与周报订阅。<DocHint label="默认站点范围" kind="detail" text="`wiki`、`ab`、`rc`、`newbie` 与 `user` 默认查询当前会话绑定的站点。\n`wiki-audit` 与 `wiki-bot` 支持直接指定目标 Wiki 地址。" />

- **页面查询**：使用 [`wiki`](#wiki-1) 查询页面、模板、魔术字与跨站条目。
- **行内触发**：启用 [`wiki-inline`](#wiki-inline) 后，在消息中直接输入 `[[标题]]` 即可查询。
- **站点审核**：通过 [`wiki-audit`](#wiki-audit) 维护允许列表与阻止列表。
- **机器人账号**：通过 [`wiki-bot`](#wiki-bot) 管理 Wiki 机器人账号。
- **日志查询**：使用 [<CommandInline command="ab" />](#ab)、[<CommandInline command="rc" />](#rc)、[<CommandInline command="newbie" />](#newbie) 与 [<CommandInline command="user" />](#user) 查询站点记录。
- **日志监控**：通过 [`wikilog`](#wikilog) 自动轮询并推送站点的最近更改。
- **周报订阅**：使用 [`weekly`](#weekly) 或 [RSS](#rss) 订阅中文 Minecraft Wiki 每周页面与茶馆周报。

## 快速开始

1. 管理员执行 [<CommandInline command="wiki set <站点地址>" />](#wiki-set) 绑定当前会话的默认 Wiki，也可在首次查询提示中点击推荐站点按钮一键完成。
2. 绑定完成后，发送 [<CommandInline command="wiki <标题>" />](#wiki-2) 即可查询页面。
3. 需要跨站查询时，管理员可通过 [<CommandInline command="wiki iw add <前缀> <站点地址>" />](#wiki-iw-add) 添加自定义 InterWiki。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wiki set https://zh.minecraft.wiki/' },
    {
      role: 'bot',
      key: 'wiki.message.set.success',
      params: { name: 'Minecraft Wiki (zh)' },
      hint: { label: '推荐按钮', kind: 'tip', text: '绑定前直接查询时，管理员也可以在提示消息中点击推荐站点按钮一键完成设置。' },
    },
    { role: 'divider', text: '绑定后查询页面' },
    { role: 'user', text: '~wiki 泥土' },
    {
      role: 'bot',
      lines: [
        '泥土（Dirt）是一种在主世界中大量生成的软质方块。',
        '`https://zh.minecraft.wiki/w/泥土`',
      ],
    },
    { role: 'divider', text: '添加自定义 InterWiki 跨站查询' },
    { role: 'user', text: '~wiki iw add en https://minecraft.wiki/' },
    { role: 'bot', key: 'wiki.message.iw.add.success', params: { iw: 'en', name: 'Minecraft Wiki' } },
  ]"
/>

## wiki

### `wiki`

<CommandUsage :usage="['wiki', 'wiki <pagename> [-l <lang>]']" :params="['pagename=页面标题，可带 InterWiki 前缀', 'lang=语言代码，如 zh、en']" permission="public" :options="[{flag: '-l', desc: '查找该页面的对应语言版本，无结果时返回当前语言。'}]" />

此命令用于查询默认 Wiki 的页面或主页。<DocHint label="表达式求值" kind="rule" text="填写标题包含模板或解析函数表达式时，先对魔术字与解析函数求值并查询其中的普通模板页面。" /> <DocHint label="前缀处理" kind="rule" text="已设置自定义前缀时自动添加前缀。\n标题包含已配置的 InterWiki 前缀时查询对应 Wiki。" />

示例：

<ChatExample
  caption="默认 button 模式。点击“渲染预览图”查看截图，点击“╳”删除回复与截图。"
  :messages="[
    { role: 'user', text: '~wiki 泥土' },
    {
      role: 'bot',
      lines: [
        '泥土（Dirt）是一种在主世界中大量生成的软质方块。',
        '`https://zh.minecraft.wiki/w/泥土`',
      ],
      hints: [
        { label: '模式回退', kind: 'rule', text: '不支持按钮时自动采用 `auto` 模式。\n执行 `wiki style card` 切换为 `card` 样式后展示为无按钮的图文卡片。' },
      ],
    },
  ]"
  :buttons="[
    {
      label: { key: 'wiki.message.render.action.button' },
      loading: '正在生成预览图',
      reply: ['机器人：![泥土页面预览](wiki-preview-dirt.jpg){natural}'],
    },
    { label: { key: 'wiki.message.render.action.delete' }, dismiss: true },
  ]"
/>

<ChatExample
  caption="省略标题时查询默认 Wiki 的主页。"
  :log="[
    '用户：~wiki',
    '机器人：欢迎来到这个完全公开、可自由编辑的Wiki，中文Minecraft Wiki。这里致力于收集一切和Minecraft系列有关的信息。任何人都可以为Wiki作出贡献！',
    '`https://zh.minecraft.wiki/`',
  ]"
/>

<ChatExample
  caption="尚未设置默认 Wiki 时，查询会提示先设置，并附带推荐 Wiki 按钮。"
  :messages="[
    { role: 'user', text: '~wiki 泥土' },
    {
      role: 'bot',
      lines: [
        { key: 'wiki.message.set.not_set', params: { cmd: '~wiki set' } },
        { key: 'wiki.message.set.not_set.recommend' },
      ],
    },
  ]"
  :buttons="[
    {
      label: 'Minecraft Wiki',
      reply: { key: 'wiki.message.set.success', params: { name: 'Minecraft Wiki (zh)' } },
    },
  ]"
/>

### `wiki magic`

<CommandUsage usage="wiki magic <expression> [-p <page>]" :params="['expression=魔术字表达式，可省略花括号', 'page=求值用的页面上下文']" permission="public" :options="[{flag: '-p', desc: '指定魔术字求值时的页面上下文，含空格的标题用引号包裹。'}]" />

此命令用于查询目标 Wiki 注册的魔术字与扩展解析函数，返回短文本或查询链接。<DocHint label="支持范围" kind="detail" text="表达式支持 `#expr`、字符串处理与站点变量。" />

示例：

<ChatExample
  :log="[
    '用户：~wiki magic #expr:6*7',
    '机器人：42',
  ]"
/>

### `wiki id`

<CommandUsage usage="wiki id <pageid> [-l <lang>]" :params="['pageid=数字页面 ID，可带 InterWiki 前缀', 'lang=语言代码，如 zh、en']" permission="public" :options="[{flag: '-l', desc: '查找该页面的对应语言版本，无结果时返回当前语言。'}]" />

此命令按照页面 ID 查询对应页面。<DocHint label="前缀规则" kind="rule" text="`<pageid>` 可以包含 InterWiki 前缀，移除前缀后必须为纯数字，否则返回错误提示。" />

示例：

<ChatExample
  :log="[
    '用户：~wiki id 6054',
    '机器人：苦力怕（Creeper）是常见的敌对生物，它会悄无声息地接近玩家，当距离目标3格以内时就会开始爆炸。',
    '`https://zh.minecraft.wiki/w/苦力怕`',
  ]"
/>

### `wiki random`

<CommandUsage usage="wiki random" permission="public" />

此命令用于随机查询一个条目命名空间页面。

示例：

<ChatExample
  :log="[
    '用户：~wiki random',
    '机器人：末影人（Enderman）是一种来自末地、会瞬移的高大黑色敌对生物。',
    '`https://zh.minecraft.wiki/w/末影人`',
  ]"
/>

### `wiki search`

<CommandUsage usage="wiki search <pagename>" :params="['pagename=搜索关键词']" permission="public" />

此命令用于搜索页面并支持按编号或按钮查询对应条目。<DocHint label="结果上限" kind="limit" text="最多返回 5 条结果。回复结果前的编号或点击按钮即可打开对应页面。" />

示例：

<ChatExample
  caption="点击编号查询页面。页面回复同样附带预览与删除按钮。"
  :messages="[
    { role: 'user', text: '~wiki search 苔藓块' },
    {
      role: 'bot',
      lines: [
        { key: 'wiki.message.search' },
        { key: 'wiki.message.search.prompt.button' },
      ],
    },
  ]"
  :buttons="[
    {
      label: '1. 苔藓块',
      loading: '正在打开页面',
      reply: [
        '机器人：苔藓块（Moss Block）是一种生成于繁茂洞穴、能在骨粉的作用下快速蔓延的植物方块。',
        '`https://zh.minecraft.wiki/w/苔藓块`',
      ],
      buttons: [
        {
          label: { key: 'wiki.message.render.action.button' },
          loading: '正在生成预览图',
          reply: ['机器人：![苔藓块页面预览](wiki-preview-moss.jpg){natural}'],
        },
        { label: { key: 'wiki.message.render.action.delete' }, dismiss: true },
      ],
    },
    {
      label: '2. 苍白苔藓块',
      loading: '正在打开页面',
      reply: [
        '机器人：苍白苔藓块（Pale Moss Block）是一种生成于苍白之园生物群系的方块。',
        '`https://zh.minecraft.wiki/w/苍白苔藓块`',
      ],
      buttons: [
        {
          label: { key: 'wiki.message.render.action.button' },
          loading: '正在生成预览图',
          reply: ['机器人：![苍白苔藓块页面预览](wiki-preview-pale-moss.jpg){natural}'],
        },
        { label: { key: 'wiki.message.render.action.delete' }, dismiss: true },
      ],
    },
  ]"
/>

### `wiki render`

<CommandUsage usage="wiki render (button|auto|off)" :params="['button|auto|off=渲染方式']" permission="admin" />

此命令用于切换页面渲染方式。

示例：

<ChatExample
  caption="button 模式：页面回复仅显示摘要、链接与预览按钮。"
  :messages="[
    { role: 'user', text: '~wiki render button' },
    {
      role: 'bot',
      key: 'wiki.message.render.button',
      hint: { label: 'button 模式', kind: 'detail', text: '在回复中附带预览与删除按钮。' },
    },
    { role: 'user', text: '~wiki 泥土' },
    {
      role: 'bot',
      lines: [
        '泥土（Dirt）是一种在主世界中大量生成的软质方块。',
        '`https://zh.minecraft.wiki/w/泥土`',
      ],
    },
  ]"
  :buttons="[
    {
      label: { key: 'wiki.message.render.action.button' },
      loading: '正在生成预览图',
      reply: ['机器人：![泥土页面预览](wiki-preview-dirt.jpg){natural}'],
    },
    { label: { key: 'wiki.message.render.action.delete' }, dismiss: true },
  ]"
/>

<ChatExample
  caption="auto 模式：发送摘要与链接后自动补发页面截图，不显示预览按钮。"
  :messages="[
    { role: 'user', text: '~wiki render auto' },
    {
      role: 'bot',
      key: 'wiki.message.render.auto',
      hint: { label: 'auto 模式', kind: 'detail', text: '发送摘要与链接后自动补发页面截图。' },
    },
    { role: 'user', text: '~wiki 泥土' },
    {
      role: 'bot',
      lines: [
        '泥土（Dirt）是一种在主世界中大量生成的软质方块。',
        '`https://zh.minecraft.wiki/w/泥土`',
        '![泥土页面预览](wiki-preview-dirt.jpg){natural}',
      ],
    },
  ]"
/>

<ChatExample
  caption="off 模式：仅发送摘要与链接，不渲染页面截图。"
  :messages="[
    { role: 'user', text: '~wiki render off' },
    {
      role: 'bot',
      key: 'wiki.message.render.off',
      hint: { label: 'off 模式', kind: 'detail', text: '停用页面渲染，仅发送摘要与链接。' },
    },
    { role: 'user', text: '~wiki 泥土' },
    {
      role: 'bot',
      lines: [
        '泥土（Dirt）是一种在主世界中大量生成的软质方块。',
        '`https://zh.minecraft.wiki/w/泥土`',
      ],
    },
  ]"
/>

### `wiki style`

<CommandUsage usage="wiki style (text|card)" :params="['text|card=消息样式']" permission="admin" platforms="QQ（官方）机器人" />

此命令用于切换 Wiki 消息样式，默认样式为 `text`。<DocHint label="card 样式规则" kind="rule" text="卡片标题使用页面标题，摘要使用页面描述，配图使用代表图的 100 像素缩略图。\n页面无代表图、包含修订号或属于差异对比时展示无图卡片。" />

示例：

<ChatExample
  caption="切换后页面查询改用卡片消息。卡片消息不支持按钮，button 预览模式改用 auto。"
  :messages="[
    { role: 'user', text: '~wiki style card' },
    {
      role: 'bot',
      key: 'wiki.message.style.card',
      hint: { label: '模式联动', kind: 'rule', text: '卡片消息不支持按钮，`button` 预览模式自动转为 `auto`。' },
    },
  ]"
/>

<ChatExample
  caption="卡片样式：查询“石头”时返回的图文卡片。"
  :log="['用户：~wiki 石头']"
  :card="{
    title: '石头',
    description: '石头（Stone）是在主世界中大量存在的方块。',
    url: 'https://zh.minecraft.wiki/w/石头',
    image: 'wiki-card-stone.png',
    domain: 'zh.minecraft.wiki',
  }"
/>

### `wiki set`

<CommandUsage usage="wiki set <wikiurl>" :params="['wikiurl=页面、站点或 API 地址']" permission="admin" :aliases="['wiki_start_site']" />

此命令用于设置当前会话的默认 Wiki，参数支持页面地址、站点地址或 API 地址。<DocHint label="覆盖规则" kind="rule" text="每个会话仅保存 1 个默认 Wiki，再次设置会覆盖原有设置。" /> <DocHint label="地址校验" kind="limit" text="地址无法解析时返回失败详情，已列入全局阻止列表时拒绝设置。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wiki set https://zh.minecraft.wiki' },
    { role: 'bot', key: 'wiki.message.set.success', params: { name: 'Minecraft Wiki (zh)' } },
  ]"
/>

### `wiki iw add`

<CommandUsage usage="wiki iw add <interwiki> <wikiurl>" :params="['interwiki=InterWiki 前缀名', 'wikiurl=站点地址，解析为 API 地址']" permission="admin" :aliases="['wiki iw set']" />

此命令用于添加自定义 InterWiki，`<wikiurl>` 会先解析为 API 地址再保存。<DocHint label="覆盖规则" kind="detail" text="前缀已存在时覆盖原有设置，地址无法解析时返回失败详情。" /> <DocHint label="命令别名" kind="tip" text="所有 `wiki iw` 子命令前缀均可替换为 `interwiki`，例如 `interwiki list`。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wiki iw add wikipedia https://zh.wikipedia.org' },
    {
      role: 'bot',
      key: 'wiki.message.iw.add.success',
      params: { iw: 'wikipedia', name: '维基百科 (zh)' },
    },
  ]"
/>

### `wiki iw remove`

<CommandUsage usage="wiki iw remove <interwiki>" :params="['interwiki=InterWiki 前缀名']" permission="admin" :aliases="['wiki iw del', 'wiki iw delete']" />

此命令用于删除自定义 InterWiki。<DocHint label="幂等行为" kind="detail" text="若前缀未设置，此命令同样返回成功。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wiki iw remove wikipedia' },
    { role: 'bot', key: 'wiki.message.iw.remove.success', params: { iw: 'wikipedia' } },
  ]"
/>

### `wiki iw list`

<CommandUsage usage="wiki iw list [--legacy]" permission="public" :options="[{flag: '--legacy', desc: '强制使用文本列表。'}]" />

此命令用于列出当前设置的自定义 InterWiki，并附带查看默认 Wiki InterWiki 的链接。<DocHint label="展示形式" kind="detail" text="平台支持图片时默认渲染为表格图片，指定 `--legacy` 时以文本列表展示。\n未设置自定义 InterWiki 时返回添加提示。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wiki iw list --legacy' },
    {
      role: 'bot',
      lines: [
        { key: 'wiki.message.iw.list.legacy' },
        'wikipedia: https://zh.wikipedia.org/w/api.php',
        {
          key: 'wiki.message.iw.list.prompt',
          params: { url: '`https://zh.minecraft.wiki/w/Special:Interwiki`' },
        },
      ],
    },
  ]"
/>

### `wiki iw get`

<CommandUsage usage="wiki iw get <interwiki>" :params="['interwiki=InterWiki 前缀名']" permission="public" />

此命令用于获取 InterWiki 对应的 API 地址。

示例：

<ChatExample
  :log="[
    '用户：~wiki iw get wikipedia',
    '机器人：`https://zh.wikipedia.org/w/api.php`',
  ]"
/>

### `wiki headers show`

<CommandUsage usage="wiki headers show" permission="public" />

此命令用于列出当前会话设置的自定义请求标头，以 JSON 对象形式返回。<DocHint label="为空时" kind="detail" text="未设置任何自定义请求标头时返回空对象 `{}`。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wiki headers show' },
    {
      role: 'bot',
      key: 'wiki.message.headers.show',
      params: { headers: '{}', cmd: '~wiki headers add', prefix: '~' },
    },
  ]"
/>

### `wiki headers add`

<CommandUsage usage="wiki headers add <headers>" :params="['headers=JSON 对象，标头名与内容']" permission="admin" />

此命令用于添加或覆盖请求标头，`<headers>` 为 JSON 对象（键为标头名称，值为标头内容）。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wiki headers add {&quot;accept-language&quot;:&quot;zh-CN&quot;}' },
    {
      role: 'bot',
      key: 'wiki.message.headers.add.success',
      params: { headers: '{&quot;accept-language&quot;:&quot;zh-CN&quot;}' },
    },
  ]"
/>

### `wiki headers remove`

<CommandUsage usage="wiki headers remove <headerkey>" :params="['headerkey=要删除的标头名']" permission="admin" />

此命令按照名称删除指定的请求标头。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wiki headers remove accept-language' },
    { role: 'bot', key: 'wiki.message.headers.add.success', params: { headers: '{}' } },
  ]"
/>

### `wiki headers reset`

<CommandUsage usage="wiki headers reset" permission="admin" />

此命令用于清空当前会话设置的全部自定义请求标头。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wiki headers reset' },
    { role: 'bot', key: 'wiki.message.headers.reset.success' },
  ]"
/>

### `wiki prefix set`

<CommandUsage usage="wiki prefix set <prefix>" :params="['prefix=拼在查询标题前的文本']" permission="admin" />

此命令用于设置查询标题时附加的前缀，设置后查询页面时会自动拼接在标题前。<DocHint label="用途" kind="tip" text="可用于统一命名空间或区分同名页面。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wiki prefix set Help:' },
    { role: 'bot', key: 'wiki.message.prefix.set.success', params: { wiki_prefix: 'Help:' } },
  ]"
/>

### `wiki prefix reset`

<CommandUsage usage="wiki prefix reset" permission="admin" />

此命令用于清除自定义前缀，恢复直接查询原始标题。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wiki prefix reset' },
    { role: 'bot', key: 'wiki.message.prefix.reset.success' },
  ]"
/>

### `wiki redlink`

<CommandUsage usage="wiki redlink (true|false)" :params="['true|false=启用或停用编辑链接']" permission="admin" />

此命令用于设置页面不存在时是否返回编辑链接。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wiki redlink true' },
    { role: 'bot', key: 'wiki.message.redlink.enable' },
  ]"
/>

## wiki-inline

<ModuleAlias names="wiki_inline, wiki_regex" />

此模块通过正则表达式匹配消息内容自动触发，支持以下语法：

- `[[标题]]`：查询页面。<DocHint label="处理限制" kind="limit" text="忽略以 `#` 开头的标题。去除重复标题后，最多处理 5 个页面。" />
- 使用双层花括号包裹的模板名称或表达式：解析模板调用、魔术字与解析函数。
- `≺标题≻` 或 `⧼标题⧽`：查询 MediaWiki 命名空间页面。
- Wiki 页面 URL：生成 Infobox 预览或返回文件，具体形式取决于页面渲染配置。

## wiki-audit

### `wiki-audit trust`

<CommandUsage usage="wiki-audit trust <wikiurl>" :params="['wikiurl=页面、站点或 API 地址']" permission="superuser" :aliases="['wiki_audit trust', 'wau trust']" />

此命令用于从 Wiki 页面、站点或 API 地址解析 API 地址，并将其添加至全局 URL 允许列表。<DocHint label="失败条件" kind="rule" text="地址无法解析或已列入阻止列表时返回失败提示。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wiki-audit trust https://zh.minecraft.wiki' },
    {
      role: 'bot',
      key: 'core.message.url-audit.allowlist.add.success',
      params: { rule: 'https://zh.minecraft.wiki/api.php' },
    },
  ]"
/>

### `wiki-audit block`

<CommandUsage usage="wiki-audit block <wikiurl>" :params="['wikiurl=页面、站点或 API 地址']" permission="superuser" :aliases="['wiki_audit block', 'wau block']" />

此命令用于从 Wiki 页面、站点或 API 地址解析 API 地址，并将其添加至全局 URL 阻止列表。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wiki-audit block https://zh.wikipedia.org' },
    {
      role: 'bot',
      key: 'core.message.url-audit.blocklist.add.success',
      params: { rule: 'https://zh.wikipedia.org/w/api.php' },
    },
  ]"
/>

### `wiki-audit distrust`

<CommandUsage usage="wiki-audit distrust <wikiurl>" :params="['wikiurl=页面、站点或 API 地址']" permission="superuser" :aliases="['wiki_audit distrust', 'wau distrust']" />

此命令用于从全局 URL 用户允许列表中移除指定的 API 地址。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wiki-audit distrust https://zh.minecraft.wiki' },
    {
      role: 'bot',
      key: 'core.message.url-audit.allowlist.remove.success',
      params: { rule: 'https://zh.minecraft.wiki/api.php' },
    },
  ]"
/>

### `wiki-audit unblock`

<CommandUsage usage="wiki-audit unblock <wikiurl>" :params="['wikiurl=页面、站点或 API 地址']" permission="superuser" :aliases="['wiki_audit unblock', 'wau unblock']" />

此命令用于从全局 URL 用户阻止列表中移除指定的 API 地址。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wiki-audit unblock https://zh.wikipedia.org' },
    {
      role: 'bot',
      key: 'core.message.url-audit.blocklist.remove.success',
      params: { rule: 'https://zh.wikipedia.org/w/api.php' },
    },
  ]"
/>

### `wiki-audit query`

<CommandUsage usage="wiki-audit query <wikiurl>" :params="['wikiurl=页面、站点或 API 地址']" permission="superuser" :aliases="['wiki_audit query', 'wau query']" />

此命令用于解析 API 地址并查询匹配的全局允许列表规则及来源。<DocHint label="未匹配时" kind="detail" text="未匹配到任何规则时返回未授权提示。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wiki-audit query https://zh.minecraft.wiki' },
    {
      role: 'bot',
      key: 'core.message.url-audit.allowlist.query.allowed',
      params: {
        url: 'https://zh.minecraft.wiki/api.php',
        rules: {
          parts: [
            '[',
            { key: 'core.message.url-audit.allowlist.source.user' },
            '] https://zh.minecraft.wiki/api.php',
          ],
        },
      },
    },
  ]"
/>

## wiki-bot

### `wiki-bot login`

<CommandUsage usage="wiki-bot login <apilink> <account> <password>" :params="['apilink=页面、站点或 API 地址', 'account=机器人账号用户名', 'password=账号密码']" permission="superuser" :aliases="['wiki_bot login', 'wbot login']" />

此命令用于登录 Wiki 机器人账号并保存账号信息。<DocHint label="异常处理" kind="rule" text="站点账号已存在时提示先登出，登录失败时返回具体原因。" />

### `wiki-bot logout`

<CommandUsage usage="wiki-bot logout <apilink>" :params="['apilink=页面、站点或 API 地址']" permission="superuser" :aliases="['wiki_bot logout', 'wbot logout']" />

此命令用于删除已保存的 Wiki 机器人账号。

### `wiki-bot toggle`

<CommandUsage usage="wiki-bot toggle (true|false)" :params="['true|false=启用或停用机器人账号']" permission="superuser" :aliases="['wiki_bot toggle', 'wbot toggle']" />

此命令用于设置当前会话是否使用 Wiki 机器人账号。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wiki-bot toggle true' },
    { role: 'bot', key: 'wiki.message.wiki-bot.toggle.enable' },
  ]"
/>

## 站点日志查询

### `ab`

<CommandUsage usage="ab [--legacy]" permission="public" :options="[{flag: '--legacy', desc: '强制使用文本模式。'}]" />

此命令用于获取默认 Wiki 的最近滥用日志。<DocHint label="展示方式" kind="detail" text="在 QQ 平台具备合并转发或渲染能力时，优先返回合并转发消息或渲染图片，否则返回纯文本。" /> <DocHint label="权限限制" kind="limit" text="获取失败或日志受查看权限限制时返回错误提示。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~ab --legacy' },
    {
      role: 'bot',
      lines: [
        '`https://zh.minecraft.wiki/w/Special:AbuseLog`',
        {
          parts: [
            '•',
            {
              key: 'wiki.message.ab.slice',
              params: {
                time: '2026-11-12 21:03:11',
                user: 'Griefer42',
                title: '草方块',
                action: 'edit',
                filter_name: '破坏性编辑',
                result: 'warn',
              },
            },
          ],
        },
      ],
    },
  ]"
/>

### `rc`

<CommandUsage usage="rc [--legacy]" permission="public" :options="[{flag: '--legacy', desc: '强制使用文本模式。'}]" />

此命令用于获取默认 Wiki 的最近更改。<DocHint label="展示方式" kind="detail" text="在 QQ 平台具备合并转发或渲染能力时，优先返回合并转发消息或渲染图片，否则返回纯文本。" /> <DocHint label="权限限制" kind="limit" text="获取失败或日志受查看权限限制时返回错误提示。" />

示例：

<ChatExample
  :log="[
    '用户：~rc --legacy',
    '机器人：`https://zh.minecraft.wiki/w/Special:RecentChanges`\n•2026-11-12 21:02:45 - 草方块 .. (+128) .. Steve\n（修正笔误）',
  ]"
/>

## 用户信息查询

### `newbie`

<CommandUsage usage="newbie" permission="public" />

此命令用于获取默认 Wiki 的新用户日志。

示例：

<ChatExample
  :log="[
    '用户：~newbie',
    '机器人：`https://zh.minecraft.wiki/w/Special:Log?type=newusers`\nNotch\nSteve\nAlex',
  ]"
/>

### `user`

<CommandUsage usage="user <username>" :params="['username=用户名，可带 InterWiki 前缀']" permission="public" />

此命令用于查询 MediaWiki 用户信息。<DocHint label="前缀规则" kind="rule" text="`<username>` 可以包含 InterWiki 前缀。\n前缀必须为已配置的 InterWiki，否则将完整输入作为用户名查询。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~user Steve' },
    {
      role: 'bot',
      lines: [
        {
          parts: [
            { key: 'wiki.message.user.username' },
            'Steve | ',
            { key: 'wiki.message.user.edited_count' },
            '128',
          ],
        },
        { parts: [{ key: 'wiki.message.user.users_groups' }, '*、user'] },
        { parts: [{ key: 'wiki.message.user.gender' }, { key: 'message.unknown' }] },
        {
          parts: [
            { key: 'wiki.message.user.registration_time' },
            '2026 年 07 月 04 日 00:48:20 (UTC+8)',
          ],
        },
      ],
    },
  ]"
/>

## wikilog

### `wikilog add wiki`

<CommandUsage usage="wikilog add wiki <apilink>" :params="['apilink=页面、站点或 API 地址']" permission="superuser" />

此命令用于将指定的 Wiki 添加至监控列表。<DocHint label="失败条件" kind="detail" text="地址无法解析时返回失败原因，已列入监控列表时返回操作失败的提示。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wikilog add wiki https://zh.minecraft.wiki' },
    { role: 'bot', key: 'wikilog.message.config.wiki.success', params: { wiki: 'Minecraft Wiki (zh)' } },
  ]"
/>

### `wikilog reset wiki`

<CommandUsage usage="wikilog reset wiki <apilink>" :params="['apilink=页面、站点或 API 地址']" permission="superuser" />

此命令用于将该 Wiki 的监控配置恢复为默认值。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wikilog reset wiki https://zh.minecraft.wiki' },
    { role: 'bot', key: 'wikilog.message.config.wiki.success', params: { wiki: 'Minecraft Wiki (zh)' } },
  ]"
/>

### `wikilog remove wiki`

<CommandUsage usage="wikilog remove wiki <apilink>" :params="['apilink=页面、站点或 API 地址']" permission="superuser" />

此命令用于从监控列表移除指定的 Wiki。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wikilog remove wiki https://zh.minecraft.wiki' },
    { role: 'bot', key: 'wikilog.message.config.wiki.success', params: { wiki: 'Minecraft Wiki (zh)' } },
  ]"
/>

### `wikilog enable`

<CommandUsage usage="wikilog enable <apilink> <logtype>" :params="['apilink=页面、站点或 API 地址', 'logtype=日志类型，ab、rc 或全名']" permission="superuser" />

此命令用于启用指定类型的日志监控，`<logtype>` 可选 `ab`、`rc` 或对应全称。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wikilog enable https://zh.minecraft.wiki ab' },
    {
      role: 'bot',
      key: 'wikilog.message.enable.log.success',
      params: { wiki: 'Minecraft Wiki (zh)', logtype: 'AbuseLog' },
    },
  ]"
/>

### `wikilog disable`

<CommandUsage usage="wikilog disable <apilink> <logtype>" :params="['apilink=页面、站点或 API 地址', 'logtype=日志类型，ab、rc 或全名']" permission="superuser" />

此命令用于停用指定类型的日志监控。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wikilog disable https://zh.minecraft.wiki ab' },
    {
      role: 'bot',
      key: 'wikilog.message.enable.log.success',
      params: { wiki: 'Minecraft Wiki (zh)', logtype: 'AbuseLog' },
    },
  ]"
/>

### `wikilog filter set`

<CommandUsage usage="wikilog filter set <apilink> <logtype> ..." :params="['apilink=页面、站点或 API 地址', 'logtype=日志类型，ab、rc 或全名']" permission="superuser" />

此命令用于为指定类型的日志设置条件过滤器，`...` 处可以填写 1 条或多条正则表达式。<DocHint label="空条件" kind="detail" text="未指定条件时提示条件为空。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wikilog filter set https://zh.minecraft.wiki ab 破坏' },
    {
      role: 'bot',
      key: 'wikilog.message.filter.set.success',
      params: { wiki: 'Minecraft Wiki (zh)', logtype: 'AbuseLog', filters: '破坏' },
    },
  ]"
/>

### `wikilog filter reset`

<CommandUsage usage="wikilog filter reset <apilink> <logtype>" :params="['apilink=页面、站点或 API 地址', 'logtype=日志类型，ab、rc 或全名']" permission="superuser" />

此命令用于重置指定类型日志的条件过滤器。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wikilog filter reset https://zh.minecraft.wiki ab' },
    {
      role: 'bot',
      key: 'wikilog.message.filter.set.success',
      params: { wiki: 'Minecraft Wiki (zh)', logtype: 'AbuseLog', filters: '*' },
    },
  ]"
/>

### `wikilog filter test`

<CommandUsage usage="wikilog filter test <filters> <example>" :params="['filters=匹配样本的正则表达式', 'example=用于匹配的样例文本']" permission="superuser" />

此命令用于测试条件过滤器能否匹配输入的示例文本，并返回匹配位置。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wikilog filter test ^bot bot_test' },
    {
      role: 'bot',
      key: 'wikilog.message.filter.test.success',
      params: { start: 0, end: 3, string: 'bot' },
    },
  ]"
/>

### `wikilog filter example`

<CommandUsage usage="wikilog filter example <example>" :params="['example=待转换的 JSON 数据']" permission="superuser" />

此命令用于将输入的 JSON 数据转换为条件过滤器可匹配的文本格式。

示例：

<ChatExample
  :log="[
    '用户：~wikilog filter example {&quot;user&quot;:&quot;Steve&quot;}',
    '机器人：user=Steve',
  ]"
/>

### `wikilog api get`

<CommandUsage usage="wikilog api get <apilink> <logtype>" :params="['apilink=页面、站点或 API 地址', 'logtype=日志类型，ab、rc 或全名']" permission="superuser" />

此命令用于获取指定 Wiki 上对应日志类型的 API 数据链接。

示例：

<ChatExample
  :log="[
    '用户：~wikilog api get https://zh.minecraft.wiki ab',
    '机器人：`https://zh.minecraft.wiki/api.php?action=query&list=abuselog&aflprop=user%7Ctitle%7Caction%7Cresult%7Cfilter%7Ctimestamp&afllimit=30`',
  ]"
/>

### `wikilog rcshow set`

<CommandUsage usage="wikilog rcshow set <apilink> ..." :params="['apilink=页面、站点或 API 地址']" permission="superuser" />

此命令用于为最近更改日志设置筛选条件，可选取值参见下文 `wikilog list` 小节。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wikilog rcshow set https://zh.minecraft.wiki !bot !minor' },
    {
      role: 'bot',
      key: 'wikilog.message.rcshow.set.success',
      params: { wiki: 'Minecraft Wiki (zh)', rcshows: '!bot\n!minor' },
    },
  ]"
/>

### `wikilog rcshow reset`

<CommandUsage usage="wikilog rcshow reset <apilink>" :params="['apilink=页面、站点或 API 地址']" permission="superuser" />

此命令用于重置最近更改日志的筛选条件。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wikilog rcshow reset https://zh.minecraft.wiki' },
    {
      role: 'bot',
      key: 'wikilog.message.rcshow.set.success',
      params: { wiki: 'Minecraft Wiki (zh)', rcshows: '' },
    },
  ]"
/>

### `wikilog bot enable`

<CommandUsage usage="wikilog bot enable <apilink>" :params="['apilink=页面、站点或 API 地址']" permission="superuser" />

此命令用于启用 Wiki 机器人账号获取日志的功能。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wikilog bot enable https://zh.minecraft.wiki' },
    { role: 'bot', key: 'wikilog.message.config.wiki.success', params: { wiki: 'Minecraft Wiki (zh)' } },
  ]"
/>

### `wikilog bot disable`

<CommandUsage usage="wikilog bot disable <apilink>" :params="['apilink=页面、站点或 API 地址']" permission="superuser" />

此命令用于停用 Wiki 机器人账号获取日志的功能。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wikilog bot disable https://zh.minecraft.wiki' },
    { role: 'bot', key: 'wikilog.message.config.wiki.success', params: { wiki: 'Minecraft Wiki (zh)' } },
  ]"
/>

### `wikilog keepalive enable`

<CommandUsage usage="wikilog keepalive enable <apilink>" :params="['apilink=页面、站点或 API 地址']" permission="superuser" />

此命令用于启用 Wiki 机器人账号的登录状态检查。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wikilog keepalive enable https://zh.minecraft.wiki' },
    { role: 'bot', key: 'wikilog.message.config.wiki.success', params: { wiki: 'Minecraft Wiki (zh)' } },
  ]"
/>

### `wikilog keepalive disable`

<CommandUsage usage="wikilog keepalive disable <apilink>" :params="['apilink=页面、站点或 API 地址']" permission="superuser" />

此命令用于停用 Wiki 机器人账号的登录状态检查。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wikilog keepalive disable https://zh.minecraft.wiki' },
    { role: 'bot', key: 'wikilog.message.config.wiki.success', params: { wiki: 'Minecraft Wiki (zh)' } },
  ]"
/>

### `wikilog note set`

<CommandUsage usage="wikilog note set <apilink> ..." :params="['apilink=页面、站点或 API 地址']" permission="superuser" />

此命令用于设置指定 Wiki 的备注，监控消息会使用该备注代替 Wiki 名称。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wikilog note set https://zh.minecraft.wiki 主站' },
    {
      role: 'bot',
      key: 'wikilog.message.note.success',
      params: { wiki: 'Minecraft Wiki (zh)', note: '主站' },
    },
  ]"
/>

### `wikilog note remove`

<CommandUsage usage="wikilog note remove <apilink>" :params="['apilink=页面、站点或 API 地址']" permission="superuser" />

此命令用于移除指定 Wiki 的备注。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wikilog note remove https://zh.minecraft.wiki' },
    {
      role: 'bot',
      key: 'wikilog.message.note.success',
      params: { wiki: 'Minecraft Wiki (zh)', note: '' },
    },
  ]"
/>

### `wikilog list`

<CommandUsage usage="wikilog list" permission="superuser" />

此命令用于列出各个 Wiki 的监控配置。

上述各命令的参数取值如下：

- **`logtype`**：`ab` / `abuselog` / `AbuseLog`（滥用日志），或 `rc` / `recentchanges` / `RecentChanges`（最近更改）。
- **`rcshow`**：正向条件支持 `anon`、`autopatrolled`、`bot`、`minor`、`patrolled`、`redirect`、`unpatrolled`。

前 6 项 `rcshow` 条件均支持添加 `!` 前缀表示排除。<DocHint label="排除写法" kind="rule" text="例如 `!bot`、`!minor`。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~wikilog list' },
    {
      role: 'bot',
      lines: [
        'https://zh.minecraft.wiki/api.php:',
        { parts: [{ key: 'wikilog.message.list.abuselog' }, { key: 'wikilog.message.enabled' }] },
        { key: 'wikilog.message.filters' },
        '&quot;破坏&quot;',
        { parts: [{ key: 'wikilog.message.recentchanges' }, { key: 'wikilog.message.enabled' }] },
        { key: 'wikilog.message.filters' },
        '&quot;!bot&quot;',
        { key: 'wikilog.message.rcshow' },
        '&quot;!bot&quot; &quot;!minor&quot;',
        { parts: [{ key: 'wikilog.message.usebot' }, { key: 'wikilog.message.disabled' }] },
        { parts: [{ key: 'wikilog.message.note' }, '主站'] },
      ],
    },
  ]"
/>

## weekly

### `weekly`

<CommandUsage usage="weekly" permission="public" />

此命令用于获取中文 Minecraft Wiki 的每周页面。<DocHint label="QQ 平台" kind="detail" text="在 QQ 平台中还会附带条目配图。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~weekly' },
    {
      role: 'bot',
      parts: [
        {
          key: 'weekly.message.prompt',
          params: {
            text: '苔藓块（Moss Block）是一种生成于繁茂洞穴、能在骨粉的作用下快速蔓延的植物方块。……',
          },
        },
        {
          key: 'weekly.message.link',
          params: {
            img: '`https://zh.minecraft.wiki/images/Moss_Block_JE1_BE1.png`',
            article: '`https://zh.minecraft.wiki/w/苔藓块`',
            link: '`https://zh.minecraft.wiki/w/Minecraft_Wiki:特色条目/Minecraft/2026#第46周`',
          },
        },
      ],
    },
  ]"
/>

### `weekly image`

<CommandUsage usage="weekly image" permission="public" />

此命令用于获取每周页面的截图版本。

示例：

<ChatExample
  :log="[
    '用户：~weekly image',
    '机器人：![每周页面截图](weekly-image-example.webp)',
  ]"
/>

### `weekly teahouse`

<CommandUsage usage="weekly teahouse" permission="public" />

此命令用于获取茶馆周报。

示例：

<ChatExample
  :log="[
    '用户：~weekly teahouse',
    '机器人：茶馆周报第 46 期\n\n……',
  ]"
/>

### `weekly teahouse image`

<CommandUsage usage="weekly teahouse image" permission="public" />

此命令用于获取茶馆周报的截图版本。

## RSS

`weekly-rss` 与 `teahouse-weekly-rss` 通过定时任务推送订阅内容：<DocHint label="推送语言" kind="detail" text="按目标会话语言发送简体中文或繁体中文版本。" /> <DocHint label="平台差异" kind="detail" text="在 QQ 平台以图片形式发送，其他平台直接发送文字与链接。" />

- `weekly-rss`：每周一 9:00 推送中文 Minecraft Wiki 的每周页面。
- `teahouse-weekly-rss`：每周一 9:30 推送茶馆周报。

### 每周页面订阅

启用 `weekly-rss` 后，机器人会按周推送中文 Minecraft Wiki 的每周页面。

示例：

<ChatExample
  caption="示例内容随当周页面变化"
  :messages="[
    { role: 'user', text: '~module enable weekly-rss' },
    { role: 'bot', key: 'core.message.module.enable.success', params: { module: 'weekly-rss' } },
    { role: 'divider', text: '' },
    {
      role: 'bot',
      lines: [
        { key: 'weekly_rss.message', params: { prefix: '~' } },
        {
          parts: [
            {
              key: 'weekly.message.prompt',
              params: {
                text: '苔藓块（Moss Block）是一种生成于繁茂洞穴、能在骨粉的作用下快速蔓延的植物方块。……',
              },
            },
            {
              key: 'weekly.message.link',
              params: {
                img: '`https://zh.minecraft.wiki/images/Moss_Block_JE1_BE1.png`',
                article: '`https://zh.minecraft.wiki/w/苔藓块`',
                link: '`https://zh.minecraft.wiki/w/Minecraft_Wiki:特色条目/Minecraft/2026#第46周`',
              },
            },
          ],
        },
      ],
    },
  ]"
/>

### 茶馆周报订阅

启用 `teahouse-weekly-rss` 后，机器人会按周推送茶馆周报。

示例：

<ChatExample
  caption="示例内容随当周推送变化"
  :messages="[
    { role: 'user', text: '~module enable teahouse-weekly-rss' },
    {
      role: 'bot',
      key: 'core.message.module.enable.success',
      params: { module: 'teahouse-weekly-rss' },
    },
    { role: 'divider', text: '' },
    {
      role: 'bot',
      lines: [
        { key: 'weekly_rss.message.teahouse-weekly-rss', params: { prefix: '~' } },
        '茶馆周报 26w46a',
        '茶馆周报更新了如下内容：',
        '  * 上周的Minecraft新闻',
        '    * Java版快照26.4-snapshot-7',
        '    * 基岩版测试版26.70.23',
        '  * ……',
      ],
    },
  ]"
/>
