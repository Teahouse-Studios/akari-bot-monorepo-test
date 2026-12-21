---
hero:
  image: /module-phigros/assets/phigros.jpg
  alt: Phigros 游戏画面
  tagline: 绑定云存档后查询 B30、单曲成绩、解锁进度与曲目资料。
  fit: cover
---

# phigros

查询 Phigros 曲目资料与随机曲目，绑定云存档后还可查询 B30、单曲成绩、解锁进度与游戏设置。

## 快速开始

1. 在私聊中执行 [<CommandInline command="phigros login" />](#phigros-login)（国服扫码登录）或 [<CommandInline command="phigros bind <SessionToken>" />](#phigros-bind) 绑定云存档。
2. 绑定完成后，使用 [<CommandInline command="phigros b30" />](#phigros-b30)、[<CommandInline command="phigros score" />](#phigros-score) 等命令查询成绩。<DocHint label="免绑定命令" kind="tip" text="查询曲目资料（`phigros song`）与随机抽取曲目（`phigros random`）无需绑定账号。" />

示例：

<ChatExample
  :image-width="180"
  :messages="[
    { role: 'user', text: '~phigros login' },
    {
      role: 'bot',
      lines: [
        { key: 'phigros.message.login.prompt', params: { seconds: 120 } },
        '![TapTap 登录二维码](assets/phigros-login-qr.png)',
        '`https://accounts.taptap.cn/device?user_code=DEMO-AKARI-0000`',
      ],
    },
    { role: 'divider', text: '在 TapTap 中确认授权' },
    { role: 'bot', key: 'phigros.message.bind.success', params: { username: 'PlayerA' } },
    { role: 'divider', text: '绑定后查询单曲成绩' },
    { role: 'user', text: '~phigros score Dlyrotz' },
    {
      role: 'bot',
      lines: [
        { key: 'phigros.message.song.title', params: { name: 'Dlyrotz', artist: 'Likey' } },
        { key: 'phigros.message.score.record', params: { difficulty: 'IN', constant: '13.7', score: 992450, acc: '99.45', rank: 'V', rks: '13.55' } },
        { key: 'phigros.message.score.no_record', params: { difficulty: 'HD', constant: '9.1' } },
      ],
    },
    { role: 'divider', text: '免绑定查询曲目资料' },
    { role: 'user', text: '~phigros song Dlyrotz' },
    {
      role: 'bot',
      lines: [
        { key: 'phigros.message.song.title', params: { name: 'Dlyrotz', artist: 'Likey' } },
        { key: 'phigros.message.song.illustrator', params: { illustrator: 'DoublePian' } },
        { key: 'phigros.message.song.chart', params: { difficulty: 'IN', constant: '13.7', charter: 'XMT小咩兔 vs. Barbarianerman' } },
      ],
    },
  ]"
/>

## 命令

### `phigros bind`

<CommandUsage usage="phigros bind <sessiontoken> [-i]" :params="['sessiontoken=云存档 SessionToken']" permission="public" :options="[{flag: '-i', desc: '表示国际服账号。'}]" :aliases="['pgr bind', 'phi bind']" />

通过云存档 SessionToken 绑定 Phigros 账号。<DocHint label="令牌格式" kind="rule" text="SessionToken 为 25 位小写字母与数字组合，格式无效时会提示错误并中止绑定。\n传入 `-i` 选项时绑定国际服账号。" />

示例：

<ChatExample
  scope="qq.group"
  :messages="[
    { role: 'user', text: '~phigros bind abcd1234efgh5678ijkl90123' },
    {
      role: 'bot',
      key: 'phigros.message.bind.warning',
      scope: 'qq.group',
      hint: { label: '公开会话保护', kind: 'rule', text: '在群聊等公开会话中执行时，机器人会先发送令牌泄露警告并撤回命令消息。' },
    },
    { role: 'bot', key: 'phigros.message.bind.success', params: { username: 'PlayerA' } },
    { role: 'divider', text: '绑定国际服账号（-i）' },
    { role: 'user', text: '~phigros bind abcd1234efgh5678ijkl90123 -i' },
    {
      role: 'bot',
      key: 'phigros.message.bind.success',
      params: { username: 'GlobalPlayer' },
      hint: { label: '服务器选择', kind: 'detail', text: '传入 `-i` 时连接国际服云存档接口读取玩家信息，建议在私聊中执行。' },
    },
  ]"
/>

### `phigros login`

<CommandUsage usage="phigros login" permission="public" :aliases="['pgr login', 'phi login']" />

通过 TapTap 扫码登录并绑定国服账号，仅限私聊使用。<DocHint label="异常处理" kind="detail" text="二维码过期、授权被取消或登录失败时，机器人会返回对应提示且保留原有绑定。" />

示例：

<ChatExample
  :image-width="180"
  :messages="[
    { role: 'user', text: '~phigros login' },
    {
      role: 'bot',
      lines: [
        { key: 'phigros.message.login.prompt', params: { seconds: 120 } },
        '![TapTap 登录二维码](assets/phigros-login-qr.png)',
        '`https://accounts.taptap.cn/device?user_code=DEMO-AKARI-0000`',
      ],
      hint: { label: '无图片回退', kind: 'rule', text: '平台支持发送图片时发送二维码与授权链接，否则仅发送授权链接。' },
    },
    { role: 'divider', text: '在群聊等公开会话中触发' },
    { role: 'bot', key: 'phigros.message.login.private_only' },
  ]"
/>

### `phigros unbind`

<CommandUsage usage="phigros unbind" permission="public" :aliases="['pgr unbind', 'phi unbind']" />

解除当前用户的云存档绑定。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~phigros unbind' },
    { role: 'bot', key: 'phigros.message.unbind.success' },
  ]"
/>

### `phigros refresh`

<CommandUsage usage="phigros refresh" permission="public" :aliases="['pgr refresh', 'phi refresh']" />

刷新当前账号的 SessionToken。<DocHint label="前置条件" kind="rule" text="使用前需要先绑定账号。刷新后原有令牌立即失效，新令牌在后台保存且隐藏明文。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~phigros refresh' },
    { role: 'bot', key: 'phigros.message.refresh.success' },
  ]"
/>

### `phigros b30`

<CommandUsage usage="phigros b30" permission="public" :aliases="['pgr b30', 'phi b30']" />

生成当前账号的 B30 成绩图片。<DocHint label="前置条件" kind="rule" text="使用前需要先绑定账号。" />

### `phigros info`

<CommandUsage usage="phigros info" permission="public" :aliases="['pgr info', 'phi info']" />

查看当前账号的概览信息。<DocHint label="前置条件" kind="rule" text="使用前需要先绑定账号。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~phigros info' },
    {
      role: 'bot',
      lines: [
        { key: 'phigros.message.info.player', params: { username: 'PlayerA' } },
        { key: 'phigros.message.info.rks', params: { rks: '15.42' } },
        { key: 'phigros.message.info.challenge', params: { rank: '金', score: '42' } },
        { key: 'phigros.message.info.game_version', params: { version: '3.10.0' } },
        { key: 'phigros.message.info.difficulty_stat', params: { difficulty: 'IN', cleared: 210, full_combo: 120, phi: 35 } },
        { key: 'phigros.message.info.data', params: { data: '12.34 MB' } },
      ],
    },
  ]"
/>

### `phigros unlock`

<CommandUsage usage="phigros unlock" permission="public" :aliases="['pgr unlock', 'phi unlock']" />

查看当前账号的解锁进度。<DocHint label="前置条件" kind="rule" text="使用前需要先绑定账号。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~phigros unlock' },
    {
      role: 'bot',
      lines: [
        { key: 'phigros.message.unlock.single', params: { count: 220 } },
        { key: 'phigros.message.unlock.collection', params: { count: 145 } },
        { key: 'phigros.message.unlock.collection_read', params: { count: 98 } },
        { key: 'phigros.message.unlock.background', params: { count: 60 } },
        { key: 'phigros.message.unlock.avatar', params: { count: 48 } },
        { key: 'phigros.message.unlock.chapter8', params: { begin: '是', second: '是', passed: '是' } },
      ],
    },
  ]"
/>

### `phigros settings`

<CommandUsage usage="phigros settings" permission="public" :aliases="['pgr settings', 'phi settings']" />

查看当前账号的游戏设置。<DocHint label="前置条件" kind="rule" text="使用前需要先绑定账号。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~phigros settings' },
    {
      role: 'bot',
      lines: [
        { key: 'phigros.message.settings.device', params: { name: 'iPad Air' } },
        { key: 'phigros.message.settings.bright', params: { value: '0.6' } },
        { key: 'phigros.message.settings.music_volume', params: { value: '1.0' } },
        { key: 'phigros.message.settings.offset', params: { value: '0' } },
        { key: 'phigros.message.settings.note_scale', params: { value: '1.0' } },
        { key: 'phigros.message.settings.chord_support', params: { value: '开' } },
        { key: 'phigros.message.settings.fcap_indicator', params: { value: '开' } },
        { key: 'phigros.message.settings.low_resolution', params: { value: '关' } },
      ],
      hint: { label: '完整字段', kind: 'detail', text: '实际回复还包含界面音效音量、打击音效与打击音效音量。' },
    },
  ]"
/>

### `phigros score`

<CommandUsage usage="phigros score <song_name>" :params="['song_name=曲名，匹配时忽略标点与大小写']" permission="public" :aliases="['pgr score', 'phi score']" />

查询指定曲目各难度的成绩，存在对应曲目封面时会附带发送。<DocHint label="前置条件" kind="rule" text="使用前需要先绑定账号。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~phigros score Dlyrotz' },
    {
      role: 'bot',
      lines: [
        { key: 'phigros.message.song.title', params: { name: 'Dlyrotz', artist: 'Likey' } },
        { key: 'phigros.message.score.record', params: { difficulty: 'IN', constant: '13.7', score: 992450, acc: '99.45', rank: 'V', rks: '13.55' } },
        { key: 'phigros.message.score.no_record', params: { difficulty: 'HD', constant: '9.1' } },
      ],
    },
  ]"
/>

### `phigros song`

<CommandUsage usage="phigros song <song_name>" :params="['song_name=曲名，匹配时忽略标点与大小写']" permission="public" :aliases="['pgr song', 'phi song']" />

查询指定曲目的资料与谱面信息，存在对应曲目封面时会附带发送。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~phigros song Dlyrotz' },
    {
      role: 'bot',
      lines: [
        { key: 'phigros.message.song.title', params: { name: 'Dlyrotz', artist: 'Likey' } },
        { key: 'phigros.message.song.illustrator', params: { illustrator: 'DoublePian' } },
        { key: 'phigros.message.song.chart', params: { difficulty: 'EZ', constant: '4.0', charter: 'Su1fuR' } },
        { key: 'phigros.message.song.chart', params: { difficulty: 'HD', constant: '9.1', charter: 'Su1fuR' } },
        { key: 'phigros.message.song.chart', params: { difficulty: 'IN', constant: '13.7', charter: 'XMT小咩兔 vs. Barbarianerman' } },
      ],
    },
  ]"
/>

### `phigros random`

<CommandUsage usage="phigros random" permission="public" :aliases="['pgr random', 'phi random']" />

随机抽取并展示一首曲目，存在对应曲目封面时会附带发送。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~phigros random' },
    {
      role: 'bot',
      lines: [
        { key: 'phigros.message.song.title', params: { name: 'Cthugha', artist: 'USAO' } },
        { key: 'phigros.message.song.illustrator', params: { illustrator: '谷地（青鸟 modified）' } },
        { key: 'phigros.message.song.chart', params: { difficulty: 'EZ', constant: '6.0', charter: 'Barbarianerman' } },
        { key: 'phigros.message.song.chart', params: { difficulty: 'HD', constant: '10.4', charter: 'Barbarianerman' } },
        { key: 'phigros.message.song.chart', params: { difficulty: 'IN', constant: '16.0', charter: 'Gausbon' } },
        { key: 'phigros.message.song.chart', params: { difficulty: 'AT', constant: '16.1', charter: '百九十八 feat. NerSAN' } },
      ],
    },
  ]"
/>

### `phigros update`

<CommandUsage usage="phigros update [--no-illus]" permission="superuser" :options="[{flag: '--no-illus', desc: '跳过曲绘下载。'}]" :aliases="['pgr update', 'phi update']" />

更新曲目信息与曲目封面，传入 `--no-illus` 时仅更新曲目信息。<DocHint label="自动更新" kind="detail" text="除定时自动更新外，超级用户也可以通过此命令手动更新。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~phigros update' },
    { role: 'bot', key: 'message.success' },
    { role: 'divider', text: '跳过曲绘下载（--no-illus）' },
    { role: 'user', text: '~phigros update --no-illus' },
    {
      role: 'bot',
      key: 'message.success',
      hint: { label: '更新范围', kind: 'detail', text: '仅更新曲目信息与定数表，跳过曲绘图片下载。' },
    },
  ]"
/>

## 常见异常提示

示例：

<ChatExample
  :messages="[
    { role: 'divider', text: '曲目资料未初始化或格式过旧' },
    { role: 'bot', key: 'phigros.message.file_not_found', params: { cmd: '~phigros update' } },
    { role: 'bot', key: 'phigros.message.file_outdated', params: { cmd: '~phigros update' } },
    { role: 'divider', text: '登录令牌失效' },
    { role: 'bot', key: 'phigros.message.token_invalid', params: { cmd: '~phigros bind' } },
    { role: 'divider', text: '云存档读取失败' },
    {
      role: 'bot',
      key: 'phigros.message.use_cache',
      hint: { label: '无缓存时', kind: 'rule', text: '无可用本机缓存时返回获取云存档失败的提示。' },
    },
  ]"
/>
