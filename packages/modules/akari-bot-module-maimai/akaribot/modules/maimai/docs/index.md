---
hero:
  image: /module-maimai/assets/maimai.jpg
  alt: maimai 游戏画面
  tagline: 查询舞萌 DX 与 CHUNITHM 的曲目、成绩、B50/B30 与评级进度。
  fit: cover
---

# maimai

查询舞萌 DX 与 CHUNITHM 的曲目资料、谱面成绩、B50/B30、名牌板、段位与评级进度，并支持绑定水鱼查分器与落雪咖啡屋账号。<DocHint label="账号要求" kind="rule" text="除特别标注外，命令对所有用户开放。\n曲目类命令无需绑定账号，成绩类命令会按玩家当前选择的数据源访问水鱼或落雪，使用前需要先绑定对应账号。" /> <DocHint label="难度参数" kind="detail" text="难度参数接受全称、3 字母缩写与中文名称（绿、黄、红、紫、白），不区分大小写。" />

## 快速开始

1. 查询曲目、谱面、定数与等级无需绑定账号，可直接使用 [<CommandInline command="maimai song" />](#maimai-song)、[<CommandInline command="maimai base" />](#maimai-base) 或 [<CommandInline command="maimai level" />](#maimai-level)。
2. 查询 [<CommandInline command="maimai b50" />](#maimai-b50)、[<CommandInline command="maimai score" />](#maimai-score) 与 [<CommandInline command="maimai plate" />](#maimai-plate) 前，请先通过 [<CommandInline command="maimai bind df" />](#maimai-bind-df)（水鱼）或 [<CommandInline command="maimai bind lx" />](#maimai-bind-lx)（落雪）绑定查分器账号。
3. 若习惯使用自然语言提问，可以直接发送“是什么歌”“有什么分”等句式。完整规则参见[正则句式](regex.md)。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~maimai bind df' },
    {
      role: 'bot',
      lines: [
        { key: 'maimai.message.oauth.prompt', params: { minutes: 5 } },
        '`https://www.diving-fish.com/oauth/device?code=ABCD-EFGH`',
        { key: 'maimai.message.oauth.public_warn' },
      ],
    },
    { role: 'divider', text: '在浏览器中完成授权' },
    { role: 'bot', key: 'maimai.message.bind.success', params: { username: 'PlayerA' } },
    { role: 'divider', text: '绑定后查询排行' },
    { role: 'user', text: '~maimai rank' },
    {
      role: 'bot',
      key: 'maimai.message.rank',
      params: {
        time: '2026-11-12 22:00:00',
        total_rank: 52340,
        average_rating: '11245',
        user: 'PlayerA',
        rating: 15820,
        rank: 1024,
        surpassing_rate: '98.04',
      },
    },
    { role: 'divider', text: '免绑定按定数搜索' },
    { role: 'user', text: '~maimai base 15' },
    {
      role: 'bot',
      lines: [
        { key: 'maimai.message.base', params: { constant: '15.0' } },
        '834 - PANDORA PARADOXXX [Re:MASTER] 15 (15.0)',
        '11663 - 系ぎて (DX) [Re:MASTER] 15 (15.0)',
      ],
    },
  ]"
/>

## 查询

### `maimai base`

<CommandUsage usage="maimai base <constant> [<constant_max>] [-p <page>]" :params="['constant=定数下限', 'constant_max=定数上限，省略时只查单一定数', 'page=页码，默认为 1']" permission="public" :options="[{flag: '-p', desc: '指定页数，默认为 1。'}]" :aliases="['mai base']" />

按定数或定数范围搜索谱面。<DocHint label="定数规则" kind="rule" text="`<constant_max>` 可以省略，定数必须大于 0。\n范围顺序相反时，机器人以较小值作为下限并提示实际区间。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~maimai base 15' },
    {
      role: 'bot',
      lines: [
        { key: 'maimai.message.base', params: { constant: '15.0' } },
        '834 - PANDORA PARADOXXX [Re:MASTER] 15 (15.0)',
        '11663 - 系ぎて (DX) [Re:MASTER] 15 (15.0)',
      ],
      hint: { label: '分页输出', kind: 'detail', text: '结果超过 1 页时，以图片形式输出。' },
    },
    { role: 'divider', text: '指定页码（-p）' },
    { role: 'user', text: '~maimai base 14.0 14.5 -p 2' },
    {
      role: 'bot',
      lines: [
        { key: 'maimai.message.base.range', params: { constant: '14.0', constant_max: '14.5' } },
        '22 - In Chaos [Re:MASTER] 14+ (14.5)',
        '...',
        { key: 'maimai.message.pages', params: { page: 2, total_pages: 5 } },
      ],
    },
  ]"
/>

### `maimai level`

<CommandUsage usage="maimai level <level> [-p <page>]" :params="['level=等级，如 13+ 或 15', 'page=页码，默认为 1']" permission="public" :options="[{flag: '-p', desc: '指定页数，默认为 1。'}]" :aliases="['mai level']" />

按照等级搜索谱面。<DocHint label="等级范围" kind="detail" text="`<level>` 可选 `1` 至 `15`，带有加号的等级仅有 `7+` 至 `14+`。\n结果超过 1 页时以图片形式输出。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~maimai level 14+' },
    { role: 'bot', lines: [{ key: 'maimai.message.level', params: { level: '14+' } }, '22 - In Chaos [Re:MASTER] 14+ (14.8)'] },
    { role: 'divider', text: '指定页码（-p）' },
    { role: 'user', text: '~maimai level 14+ -p 2' },
    {
      role: 'bot',
      lines: [
        { key: 'maimai.message.level', params: { level: '14+' } },
        '834 - PANDORA PARADOXXX [MASTER] 14+ (14.7)',
        '...',
        { key: 'maimai.message.pages', params: { page: 2, total_pages: 3 } },
      ],
    },
  ]"
/>

### `maimai new`

<CommandUsage usage="maimai new [-p <page>]" :params="['page=页码，默认为 1']" permission="public" :options="[{flag: '-p', desc: '指定页数，默认为 1。'}]" :aliases="['mai new']" />

查看当前版本的新曲。<DocHint label="分页输出" kind="detail" text="结果超过 1 页时，以图片形式输出。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~maimai new' },
    { role: 'bot', lines: [{ key: 'maimai.message.new' }, '1736 - プリズム△▽リズム', '1819 - AFTER PANDORA'] },
    { role: 'divider', text: '指定页码（-p）' },
    { role: 'user', text: '~maimai new -p 2' },
    {
      role: 'bot',
      lines: [
        { key: 'maimai.message.new' },
        '1820 - Sample Track (DX)',
        '...',
        { key: 'maimai.message.pages', params: { page: 2, total_pages: 2 } },
      ],
    },
  ]"
/>

### `maimai search`

<CommandUsage usage="maimai search <keyword> [-p <page>]" :params="['keyword=歌名或其中的一部分', 'page=页码，默认为 1']" permission="public" :options="[{flag: '-p', desc: '指定页数，默认为 1。'}]" :aliases="['mai search']" />

按照歌曲名称搜索曲目，`<keyword>` 可以仅提供歌曲名称的一部分。<DocHint label="匹配范围" kind="detail" text="搜索仅匹配歌曲名称。" /> <DocHint label="分页输出" kind="detail" text="结果超过 1 页时以图片形式输出。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~maimai search PANDORA' },
    { role: 'bot', lines: [{ key: 'maimai.message.search', params: { keyword: 'PANDORA' } }, '834 - PANDORA PARADOXXX', '1819 - AFTER PANDORA'] },
    { role: 'divider', text: '指定页码（-p）' },
    { role: 'user', text: '~maimai search STAR -p 2' },
    {
      role: 'bot',
      lines: [
        { key: 'maimai.message.search', params: { keyword: 'STAR' } },
        '11663 - Sample Star Track',
        '...',
        { key: 'maimai.message.pages', params: { page: 2, total_pages: 3 } },
      ],
    },
  ]"
/>

### `maimai id`

<CommandUsage usage="maimai id <id>" :params="['id=歌曲 ID，可加 id 前缀']" permission="public" :aliases="['mai id']" />

按照 `<id>` 查询歌曲信息与各难度定数。<DocHint label="宴会场曲目" kind="detail" text="`<id>` 大于 100000 时按照宴会场曲目处理，读取宴会场资料并附带评语输出。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~maimai id 834' },
    {
      role: 'bot',
      lines: [
        '834 - PANDORA PARADOXXX',
        {
          key: 'maimai.message.song',
          params: {
            artist: '削除',
            genre: 'maimai',
            bpm: 150,
            version: 'maimai FiNALE',
            level: '7.7/11.5/13.9/14.9/15.0',
          },
        },
      ],
    },
  ]"
/>

### `maimai song`

<CommandUsage usage="maimai song <id_or_alias>" :params="['id_or_alias=歌曲 ID 或歌名、别名']" permission="public" :aliases="['mai song']" />

按照 ID、歌曲名称或别名查询歌曲信息与各难度定数。<DocHint label="解析规则" kind="rule" text="携带 `id` 前缀时直接按 ID 查询，其余情况同时按歌曲名称、数字 ID 与别名匹配。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~maimai song id11207' },
    {
      role: 'bot',
      lines: [
        '11207 - Ether Strike (DX)',
        {
          key: 'maimai.message.song',
          params: {
            artist: 'Akira Complex',
            genre: 'GAME & VARIETY',
            bpm: 156,
            version: 'maimai でらっくす Splash',
            level: '4.0/7.7/10.8/13.9',
          },
        },
      ],
    },
    { role: 'divider', text: '匹配到多首歌曲' },
    {
      role: 'bot',
      lines: [
        { key: 'maimai.message.disambiguation' },
        '834 - PANDORA PARADOXXX',
        '1819 - AFTER PANDORA',
        { key: 'maimai.message.disambiguation.song.prompt', params: { cmd: '~maimai song id' } },
      ],
    },
  ]"
/>

### `maimai chart`

<CommandUsage usage="maimai chart <id_or_alias>" :params="['id_or_alias=歌曲 ID 或歌名、别名']" permission="public" :aliases="['mai chart']" />

查询各难度谱面的物量、定数与谱师。<DocHint label="解析规则" kind="detail">解析规则与 <CommandInline command="maimai song" /> 相同，多首匹配时返回候选列表。</DocHint> <DocHint label="宴会场谱面" kind="detail" text="宴会场曲目额外输出评语、推荐玩家数与物量。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~maimai chart id834' },
    {
      role: 'bot',
      lines: [
        '834 - PANDORA PARADOXXX',
        { key: 'maimai.message.chart.sd', params: { diff: 'Basic', level: '7+', ds: '7.7', tap: 257, hold: 29, slide: 15, brk: 6 } },
      ],
    },
  ]"
/>

### `maimai alias`

<CommandUsage usage="maimai alias <sid>" :params="['sid=歌曲 ID，可加 id 前缀']" permission="public" :aliases="['mai alias']" />

查询歌曲的别名，`<sid>` 可以添加 `id` 前缀。<DocHint label="输出形式" kind="detail" text="别名达到 20 条时以图片形式输出。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~maimai alias id834' },
    {
      role: 'bot',
      lines: [
        { key: 'maimai.message.alias', params: { title: 'PANDORA PARADOXXX' } },
        '潘多拉',
        '潘',
      ],
    },
  ]"
/>

### `maimai random`

<CommandUsage usage="maimai random" permission="public" :aliases="['mai random']" />

从全部曲目中随机抽取一首歌曲，返回歌曲信息与各难度的定数。<DocHint label="抽曲提示" kind="tip" text="随机抽取完全取决于运气，抽到打不过的谱面时可以再执行一次。" />

示例：

<ChatExample
  :log="[
    '用户：~maimai random',
    '机器人：11810 - ATLAS RUSH (DX)',
    '5.0/7.8/12.6/14.7',
  ]"
/>

### `maimai random <diff+level>`

<CommandUsage usage="maimai random <diff+level> [<dx_type>]" :params="['diff+level=难度与等级组合，如紫14+，* 为不限', 'dx_type=谱面类型 dx 或 sd，也可写中文']" permission="public" :aliases="['mai random']" />

按照难度、等级与类型随机抽取曲目。<DocHint label="参数格式" kind="rule" text="`<diff+level>` 连写（例如 `紫14+`），`*` 表示不限。\n`<dx_type>` 可选 `dx`/`sd`/`标准`/`標準`。" />

示例：

<ChatExample
  :log="[
    '用户：~maimai random 紫14+ dx',
    '机器人：11026 - TEmPTaTiON (DX)',
    '6.0/8.5/12.6/14.7',
  ]"
/>

### `maimai scoreline`

<CommandUsage usage="maimai scoreline <id_or_alias> <diff>" :params="['id_or_alias=歌曲 ID 或歌名、别名', 'diff=谱面难度全称、缩写或中文']" permission="public" :aliases="['mai scoreline']" />

查询谱面分数线，输出 101% 目标分数表以及单个 BREAK 取值为 2550 与 2000 时的换算关系。<DocHint label="难度格式" kind="detail" text="`<diff>` 接受难度全称、3 字母缩写与中文名称。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~maimai scoreline id834 Master' },
    {
      role: 'bot',
      lines: [
        '834 - PANDORA PARADOXXX [Master]',
        { key: 'maimai.message.scoreline', params: { b2t_2550_great: '0.316', b2t_2000_great: '5.759' } },
      ],
    },
  ]"
/>

### `maimai calc`

<CommandUsage usage="maimai calc <base> <score>" :params="['base=谱面定数', 'score=达成率，如 100.5']" permission="public" :aliases="['mai calc']" />

按照谱面定数 `<base>` 与达成率 `<score>` 计算单曲 Rating。

示例：

<ChatExample
  :log="[
    '用户：~maimai calc 13.9 100.5',
    '机器人：312',
  ]"
/>

### `maimai grade`

<CommandUsage usage="maimai grade <grade>" :params="['grade=段位名称，如十段、真初段']" permission="public" :aliases="['mai grade']" />

查询段位认定列表。<DocHint label="段位范围" kind="detail" text="`<grade>` 支持普通段位、真段位与 EXPERT / MASTER 各级，例如 `十段`、`真初段`、`MASTER超上级`。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~maimai grade 十段' },
    {
      role: 'bot',
      key: 'maimai.message.grade',
      params: {
        grade: '十段',
        content: '840 - Imperishable Night 2006 (2016 Refine) [Master] 13+\n11207 - Ether Strike (DX) [Master] 13+',
        life: 900,
        condition: 'GREAT-2/GOOD-2/MISS-5/CLEAR+30',
      },
    },
  ]"
/>

## 成绩查询

### `maimai b50`

<CommandUsage usage="maimai b50 [<user>]" :params="['user=水鱼用户名或落雪好友码']" permission="public" :aliases="['mai b50']" />

查询玩家的 B50 列表并生成图片。<DocHint label="水鱼数据源" kind="rule" text="`<user>` 为查分器用户名。\n省略参数时查询已绑定账号，在 QQ 平台未绑定账号时按 QQ 号查询。" /> <DocHint label="落雪数据源" kind="rule" text="`<user>` 为好友码。省略参数时使用已绑定账号的令牌。" />

### `maimai score`

<CommandUsage usage="maimai score <id_or_alias>" :params="['id_or_alias=歌曲 ID 或歌名、别名']" permission="public" :aliases="['mai score']" />

查询已绑定账号在指定曲目各难度的成绩。<DocHint label="解析规则" kind="detail"><CommandInline command="maimai song" /> 与此命令采用相同的 `<id_or_alias>` 解析方式。</DocHint>

### `maimai plate`

<CommandUsage usage="maimai plate <plate> [-l]" :params="['plate=名牌板名称，如舞神']" permission="public" :options="[{flag: '-l', desc: '输出完成表图片。'}]" :aliases="['mai plate']" />

查看已绑定账号的名牌板完成进度，`<plate>` 按游戏内名称填写，指定 `-l` 时输出完成表图片。<DocHint label="不支持列表" kind="limit" text="真将以及除“霸者”与“覇者”以外的“者”类名牌板均不支持查询。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~maimai plate 舞神' },
    {
      role: 'bot',
      lines: [
        { key: 'maimai.message.plate.prompt', params: { plate: '舞神' } },
        { key: 'maimai.message.plate.master', params: { song_remain: 12 } },
        { key: 'maimai.message.plate.difficult', params: { song_remain: 5 } },
      ],
    },
    { role: 'divider', text: '输出完成表图片（-l）' },
    { role: 'user', text: '~maimai plate 舞神 -l' },
    {
      role: 'bot',
      text: '[舞神完成表图片]',
      hint: { label: '选项效果', kind: 'detail', text: '传入 `-l` 时改为发送该名牌板的完成表图片。' },
    },
  ]"
/>

### `maimai process`

<CommandUsage usage="maimai process <level> <goal> [-l]" :params="['level=等级，如 13+ 或 15', 'goal=目标评价，如 AP 或 FDX+']" permission="public" :options="[{flag: '-l', desc: '输出完成表图片。'}]" :aliases="['mai process']" />

查看玩家在指定等级的目标评价完成进度，指定 `-l` 时输出完成表图片。<DocHint label="可选参数" kind="detail" text="等级为 `1`–`15`（`7+`–`14+`）。\n目标支持 `A`–`SSS+`、`FC`/`AP` 或 `SYNC`/`FDX+`。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~maimai process 14+ SSS+' },
    { role: 'bot', key: 'maimai.message.process', params: { song_remain: 8, level: '14+', goal: 'SSS+' } },
    { role: 'divider', text: '输出完成表图片（-l）' },
    { role: 'user', text: '~maimai process 14+ SSS+ -l' },
    {
      role: 'bot',
      text: '[14+ 级 SSS+ 完成表图片]',
      hint: { label: '选项效果', kind: 'detail', text: '传入 `-l` 时改为发送该等级目标的完成表图片。' },
    },
  ]"
/>

### `maimai scorelist`

<CommandUsage usage="maimai scorelist <level> [-p <page>]" :params="['level=等级，如 13+ 或 15', 'page=页码，默认为 1']" permission="public" :options="[{flag: '-p', desc: '指定页数。'}]" :aliases="['mai scorelist']" />

查看已绑定账号在指定等级的分数列表。<DocHint label="页码回退" kind="rule" text="`-p` 参数不是数字时，机器人按照第 1 页处理。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~maimai scorelist 14+ -p 2' },
    {
      role: 'bot',
      lines: [
        { key: 'maimai.message.scorelist', params: { user: 'PlayerA', level: '14+' } },
        '22 - In Chaos [Re:MASTER] 14.8 100.5120% FC+',
        '...',
        { key: 'maimai.message.pages', params: { page: 2, total_pages: 3 } },
      ],
      hint: { label: '页码说明', kind: 'detail', text: '传入 `-p 2` 跳转至第 2 页成绩列表。' },
    },
  ]"
/>

### `maimai rank`

<CommandUsage usage="maimai rank" permission="public" :aliases="['mai rank']" />

查看水鱼的全服分数排行榜。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~maimai rank' },
    {
      role: 'bot',
      key: 'maimai.message.rank',
      params: {
        time: '2026-11-12 22:00:00',
        total_rank: 52340,
        average_rating: '11245',
        user: 'PlayerA',
        rating: 15820,
        rank: 1024,
        surpassing_rate: '98.04',
      },
    },
    { role: 'divider', text: '当前数据源为落雪' },
    { role: 'bot', key: 'maimai.message.rank.df_only', params: { cmd: '~maimai switch df' } },
  ]"
/>

## 账号绑定

### `maimai bind df`

<CommandUsage usage="maimai bind df" permission="public" :aliases="['mai bind df']" />

通过设备码流程绑定水鱼（Diving-Fish）查分器账号。<DocHint label="通用绑定" kind="tip" text="该绑定同时适用于 CHUNITHM。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~maimai bind df' },
    {
      role: 'bot',
      lines: [
        { key: 'maimai.message.oauth.prompt', params: { minutes: 5 } },
        '`https://www.diving-fish.com/oauth/device?code=ABCD-EFGH`',
        { key: 'maimai.message.oauth.public_warn' },
      ],
    },
    { role: 'divider', text: '浏览器完成授权后' },
    { role: 'bot', key: 'maimai.message.bind.success', params: { username: 'PlayerA' } },
  ]"
/>

### `maimai unbind df`

<CommandUsage usage="maimai unbind df" permission="public" :aliases="['mai unbind df']" />

解除水鱼账号绑定，同时撤销授权。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~maimai unbind df' },
    { role: 'bot', key: 'maimai.message.unbind.success' },
  ]"
/>

### `maimai bind lx`

<CommandUsage usage="maimai bind lx [<auth_code>]" :params="['auth_code=落雪授权码或回调地址']" permission="public" :aliases="['mai bind lx']" />

通过授权码流程绑定落雪咖啡屋查分器账号。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~maimai bind lx' },
    {
      role: 'bot',
      lines: [
        { key: 'maimai.message.oauth.lx.prompt', params: { cmd: '~maimai bind lx' } },
        '`https://maimai.lxns.net/oauth/authorize?client_id=...`',
      ],
    },
    { role: 'user', text: '~maimai bind lx 9f3c2a1b4d' },
    { role: 'bot', key: 'maimai.message.bind.success', params: { username: 'PlayerA' } },
  ]"
/>

### `maimai unbind lx`

<CommandUsage usage="maimai unbind lx" permission="public" :aliases="['mai unbind lx']" />

解除落雪账号绑定。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~maimai unbind lx' },
    { role: 'bot', key: 'maimai.message.unbind.success' },
  ]"
/>

## 查分器设置

### `maimai switch`

<CommandUsage usage="maimai switch (df|lx)" :params="['df|lx=目标数据源，df 为水鱼，lx 为落雪']" permission="public" :aliases="['mai switch']" />

将你的数据源切换为水鱼（`df`）或落雪（`lx`）。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~maimai switch lx' },
    { role: 'bot', key: 'maimai.message.switch', params: { source: { key: 'maimai.message.source.lx' } } },
    { role: 'divider', text: '目标数据源未绑定' },
    { role: 'bot', key: 'maimai.message.switch.unbound', params: { source: { key: 'maimai.message.source.lx' }, cmd: '~maimai bind lx' } },
  ]"
/>

## 数据更新

### `maimai update`

<CommandUsage usage="maimai update [--no-cover]" permission="superuser" :options="[{flag: '--no-cover', desc: '跳过曲绘下载。'}]" :aliases="['mai update']" />

更新曲目库与别名库，默认同时下载曲目封面。<DocHint label="选项说明" kind="detail" text="指定 `--no-cover` 时跳过封面下载。" /> <DocHint label="定时任务" kind="detail" text="每日 0 点的定时任务仅更新别名。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~maimai update' },
    { role: 'bot', key: 'message.success' },
    { role: 'divider', text: '跳过曲绘下载（--no-cover）' },
    { role: 'user', text: '~maimai update --no-cover' },
    {
      role: 'bot',
      key: 'message.success',
      hint: { label: '更新范围', kind: 'detail', text: '仅更新曲目库与别名库，跳过曲绘图片下载。' },
    },
  ]"
/>

## 正则句式

机器人会自动识别并查询以“是什么歌”结尾的消息。`<ID 或别名>是什么歌` 支持按歌曲 ID（可添加 `id` 前缀）、歌曲名称或别名查询歌曲信息。<DocHint label="更多句式" kind="detail" text="同类句式还包括“有什么别名”“有什么分”“段位表”“进度”与“完成表”。" />

完整句式参见[正则句式](regex.md)。

## CHUNITHM

关于 CHUNITHM 的命令、数据源及其与舞萌 DX 的差异，请参见 [CHUNITHM](chunithm.md)。
