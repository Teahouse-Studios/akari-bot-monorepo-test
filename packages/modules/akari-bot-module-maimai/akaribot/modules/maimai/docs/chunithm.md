---
title: CHUNITHM
order: 30
description: CHUNITHM 的命令、数据源与相对舞萌 DX 的差异。
---

# CHUNITHM

查询 CHUNITHM 的曲目资料、谱面详情与 B30 成绩。除 <CommandInline command="chunithm update" /> 外，所有命令对所有用户开放。

<NoticeBox type="info">

CHUNITHM 的曲目资料与封面均来自落雪咖啡屋。成绩数据按照玩家选择的数据源读取，默认为落雪。若实例未配置落雪 OAuth，则使用水鱼查分器。

在舞萌 DX 中绑定的水鱼或落雪账号可直接用于 CHUNITHM。

</NoticeBox>

## 查询

### `chunithm base`

<CommandUsage usage="chunithm base <constant> [<constant_max>] [-p <page>]" :params="['constant=定数下限', 'constant_max=定数上限', 'page=页码']" permission="public" :options="[{flag: '-p <page>', desc: '指定页数，默认为 1。'}]" :aliases="['chu base']" />

按定数或定数范围搜索谱面，结果按歌曲 ID 排序。<DocHint label="区间交换" kind="rule" text="上下限顺序相反时会自动交换。" /> <DocHint label="无效定数" kind="limit" text="定数小于或等于 0 时返回无效等级提示。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~chunithm base 14.8' },
    { role: 'bot', lines: [{ key: 'maimai.message.base', params: { constant: '14.8' } }, '118 - 腐れ外道とチョコレゐト Ultima 14+ (14.8)'] },
    { role: 'divider', text: '指定页码（-p）' },
    { role: 'user', text: '~chunithm base 14.0 14.5 -p 2' },
    {
      role: 'bot',
      lines: [
        { key: 'maimai.message.base.range', params: { constant: '14.0', constant_max: '14.5' } },
        '118 - 腐れ外道とチョコレゐト Ultima 14+ (14.5)',
        '...',
        { key: 'maimai.message.pages', params: { page: 2, total_pages: 4 } },
      ],
      hint: { label: '渲染回退', kind: 'rule', text: '结果超过 1 页时渲染为图片发送，渲染失败时以纯文本形式发送并附带页码提示。' },
    },
  ]"
/>

### `chunithm level`

<CommandUsage usage="chunithm level <level> [-p <page>]" :params="['level=等级，如 14+', 'page=页码']" permission="public" :options="[{flag: '-p <page>', desc: '指定页数，默认为 1。'}]" :aliases="['chu level']" />

按照等级搜索谱面，例如 `14` 或 `14+`。<DocHint label="输出格式" kind="detail">分页与输出格式与 <CommandInline command="chunithm base" /> 相同。</DocHint>

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~chunithm level 14+' },
    { role: 'bot', lines: [{ key: 'maimai.message.level', params: { level: '14+' } }, '7 - 初音ミクの消失 Master 14+ (14.5)'] },
    { role: 'divider', text: '指定页码（-p）' },
    { role: 'user', text: '~chunithm level 14+ -p 2' },
    {
      role: 'bot',
      lines: [
        { key: 'maimai.message.level', params: { level: '14+' } },
        '118 - 腐れ外道とチョコレゐト Ultima 14+ (14.8)',
        '...',
        { key: 'maimai.message.pages', params: { page: 2, total_pages: 3 } },
      ],
    },
  ]"
/>

### `chunithm search`

<CommandUsage usage="chunithm search <keyword> [-p <page>]" :params="['keyword=歌名或其一部分', 'page=页码']" permission="public" :options="[{flag: '-p <page>', desc: '指定页数，默认为 1。'}]" :aliases="['chu search']" />

按照歌曲名称搜索曲目，关键词可以为歌曲名称的一部分，仅匹配歌曲名称。<DocHint label="输出格式" kind="detail">分页与输出格式与 <CommandInline command="chunithm base" /> 相同。</DocHint>

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~chunithm search Grievous' },
    { role: 'bot', lines: [{ key: 'maimai.message.search', params: { keyword: 'Grievous' } }, '751 - Grievous Lady'] },
    { role: 'divider', text: '指定页码（-p）' },
    { role: 'user', text: '~chunithm search 初音 -p 2' },
    {
      role: 'bot',
      lines: [
        { key: 'maimai.message.search', params: { keyword: '初音' } },
        '7 - 初音ミクの消失',
        '...',
        { key: 'maimai.message.pages', params: { page: 2, total_pages: 2 } },
      ],
    },
  ]"
/>

### `chunithm chart`

<CommandUsage usage="chunithm chart <song>" :params="['song=歌曲 ID 或完整歌名']" permission="public" :aliases="['chu chart']" />

查询各难度的谱面物量与谱师，并附带曲目封面。<DocHint label="解析规则" kind="detail" text="纯数字或携带 `id` 前缀时按 ID 解析（例如 `id1086`），其余情况仅按完整歌曲名称匹配。" /> <DocHint label="特殊谱面" kind="detail" text="WORLD'S END 谱面仅有 1 档难度，定数使用星级表示。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~chunithm chart 751' },
    {
      role: 'bot',
      lines: [
        '751 - Grievous Lady',
        {
          key: 'chunithm.message.chart',
          params: {
            diff: 'Basic',
            level: '4',
            ds: '4.0',
            tap: 205,
            hold: 144,
            slide: 168,
            air: 52,
            flick: 0,
            charter: '-',
          },
        },
      ],
    },
  ]"
/>

### `chunithm id`

<CommandUsage usage="chunithm id <id>" :params="['id=歌曲 ID']" permission="public" :aliases="['chu id']" />

按照 ID 查询歌曲资料并附带曲目封面。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~chunithm id 751' },
    {
      role: 'bot',
      lines: [
        '751 - Grievous Lady',
        {
          key: 'chunithm.message.song',
          params: {
            artist: 'Team Grimoire vs Laur「Arcaea」',
            genre: 'VARIETY',
            bpm: 210,
            version: 'CHUNITHM AMAZON PLUS',
            level: '4.0/9.0/12.4/14.8',
          },
        },
      ],
    },
  ]"
/>

### `chunithm song`

<CommandUsage usage="chunithm song <song>" :params="['song=歌曲 ID 或完整歌名']" permission="public" :aliases="['chu song']" />

按照歌曲 ID 或完整歌曲名称查询歌曲资料。<DocHint label="解析规则" kind="detail">格式与 <CommandInline command="chunithm id" /> 相同，纯数字或 `id` 前缀按 ID 解析。</DocHint>

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~chunithm song 7' },
    {
      role: 'bot',
      lines: [
        '7 - 初音ミクの消失',
        {
          key: 'chunithm.message.song',
          params: {
            artist: 'cosMo＠暴走P',
            genre: 'niconico',
            bpm: 240,
            version: 'CHUNITHM AIR',
            level: '5.0/8.0/12.0/14.5',
          },
        },
      ],
    },
  ]"
/>

### `chunithm random`

<CommandUsage usage="chunithm random [<diff+level>]" :params="['diff+level=难度与等级连写，如 紫14+']" permission="public" :aliases="['chu random']" />

按条件随机抽取一首 CHUNITHM 曲目，未提供参数时从全部曲目中抽取。<DocHint label="筛选语法" kind="rule" text="`<diff+level>` 连写（例如 `紫14+`），难度支持全称、缩写与中文（包含 Ultima）。" /> <DocHint label="筛选限制" kind="limit" text="不支持 DX / 标准类型筛选与 `*` 通配，必须同时指定等级。" />

示例：

<ChatExample
  :log="[
    '用户：~chunithm random 紫14+',
    '机器人：33 - Blue Noise',
    '2/7/10.1/14.5',
  ]"
/>

## 成绩查询

### `chunithm b30`

<CommandUsage usage="chunithm b30 [<user>]" :params="['user=水鱼用户名或落雪好友码']" permission="public" :aliases="['chu b30']" />

生成玩家的 CHUNITHM B30 成绩图片，省略参数时查询已绑定的账号。<DocHint label="水鱼数据源" kind="rule" text="`<user>` 为水鱼用户名。" /> <DocHint label="落雪数据源" kind="limit" text="`<user>` 为落雪好友码。\n按好友码查询他人成绩时，实例需要配置落雪开发者令牌，未配置时仅能查询已绑定的账号。" />

## 账号绑定

### `chunithm bind df`

<CommandUsage usage="chunithm bind df" permission="public" :aliases="['chu bind df']" />

通过设备码流程绑定水鱼查分器账号，授权完成后绑定即时生效。<DocHint label="未配置时" kind="limit" text="实例未配置水鱼 OAuth 时返回未配置 `client_id` 的提示。" />

### `chunithm unbind df`

<CommandUsage usage="chunithm unbind df" permission="public" :aliases="['chu unbind df']" />

解除水鱼账号绑定，同时撤销授权。

### `chunithm bind lx`

<CommandUsage usage="chunithm bind lx [<auth_code>]" :params="['auth_code=落雪授权码或回调地址']" permission="public" :aliases="['chu bind lx']" />

绑定落雪咖啡屋账号。未提供参数时返回授权链接，传入授权码或回调地址时完成绑定。

### `chunithm unbind lx`

<CommandUsage usage="chunithm unbind lx" permission="public" :aliases="['chu unbind lx']" />

解除落雪账号绑定。

## 查分器维护

### `chunithm switch`

<CommandUsage usage="chunithm switch (df|lx)" :params="['df|lx=目标数据源，df 为水鱼，lx 为落雪']" permission="public" :aliases="['chu switch']" />

将你的 CHUNITHM 数据源切换为水鱼（`df`）或落雪（`lx`）。<DocHint label="未绑定时" kind="rule" text="目标数据源未绑定时保持当前数据源不变，并返回对应的绑定命令。" />

### `chunithm update`

<CommandUsage usage="chunithm update [--no-cover]" permission="superuser" :options="[{flag: '--no-cover', desc: '跳过封面下载。'}]" :aliases="['chu update']" />

从落雪重新获取曲目表与封面，指定 `--no-cover` 时跳过封面下载。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~chunithm update' },
    { role: 'bot', key: 'message.success' },
    { role: 'divider', text: '跳过封面下载（--no-cover）' },
    { role: 'user', text: '~chunithm update --no-cover' },
    {
      role: 'bot',
      key: 'message.success',
      hint: { label: '更新范围', kind: 'detail', text: '仅更新曲目表，跳过封面图片下载。' },
    },
  ]"
/>

## 与舞萌 DX 的差异

下表列出 CHUNITHM 与舞萌 DX 模块的主要差异：

| 方面 | CHUNITHM | 舞萌 DX |
| --- | --- | --- |
| 默认数据源 | 落雪（未配置落雪 OAuth 时使用水鱼） | 水鱼 |
| 成绩图片 | B30，附带 N20 | B50 |
| 曲目资料 | 落雪曲目表 | 水鱼曲目库 |
| 别名 | 无别名命令，`chart` 与 `song` 按照完整歌曲名称匹配 | 支持别名查询与别名库 |
| 更新内容 | 曲目表与封面 | 曲目库、别名与封面 |

与舞萌 DX 相比，CHUNITHM 不包含新曲（`new`）、别名（`alias`）、段位与进度（`grade`、`plate`、`process`）、分数线与计算（`scoreline`、`calc`）以及成绩排行榜类命令（`rank`、`score`、`scorelist`、`b50`）。CHUNITHM 的曲目资料来自落雪咖啡屋，与舞萌 DX 的曲目库各自独立更新。
