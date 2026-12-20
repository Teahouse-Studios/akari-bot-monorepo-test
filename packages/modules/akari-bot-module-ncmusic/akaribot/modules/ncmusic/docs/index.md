# ncmusic

此模块用于搜索网易云音乐歌曲并查询歌曲详情。在支持的平台中，机器人还可以直接发送音乐卡片。

## 命令

### `ncmusic search`

<CommandUsage usage="ncmusic search <keyword> [--legacy]" :params="['keyword=搜索关键词']" permission="public" :options="[{flag: '--legacy', desc: '强制使用文本模式。'}]" />

此命令用于搜索网易云音乐歌曲并引导选择详情，最多返回前 10 首匹配结果。<DocHint label="展示模式" kind="detail" text="平台支持图片且未指定 `--legacy` 时以表格图片展示编号、歌曲名称、歌手、专辑名称与 ID。\n指定 `--legacy`、平台不支持图片或图片生成失败时展示为文本列表。" /><DocHint label="交互分支" kind="rule" text="仅 1 首结果时询问是否查看详情，多首结果时等待回复编号。\n超过 10 首时附带折叠提示。\n无匹配结果时返回未找到结果的提示。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~ncmusic search 起风了 --legacy' },
    {
      role: 'bot',
      lines: [
        { key: 'ncmusic.message.search.result' },
        '1 - 起风了——买辣椒也用券《起风了》（1330348068）',
        '2 - 起风了——吴青峰《起风了》（133998）',
        { key: 'message.collapse', params: { amount: 10 } },
        { key: 'ncmusic.message.search.prompt' },
      ],
      hint: { label: '编号校验', kind: 'limit', text: '回复非数字返回编号无效提示，超出结果范围返回编号超出范围提示。' },
    },
    { role: 'user', text: '1' },
    {
      role: 'bot',
      lines: [
        'https://music.163.com/#/song?id=1330348068',
        {
          key: 'ncmusic.message.info',
          params: {
            name: '起风了',
            id: '1330348068',
            artists: '买辣椒也用券',
            album: '起风了',
            album_id: '74715426',
          },
        },
      ],
      hint: { label: 'QQ 音乐卡片', kind: 'detail', text: '在 QQ 平台且实例已启用音乐卡片时，直接发送音乐卡片。' },
    },
    { role: 'divider', text: '异常与单条结果' },
    { role: 'user', text: 'abc' },
    { role: 'bot', key: 'ncmusic.message.search.invalid.non_digital' },
    { role: 'user', text: '99' },
    { role: 'bot', key: 'mod_dl.message.invalid.out_of_range' },
  ]"
/>

### `ncmusic <sid>`

<CommandUsage usage="ncmusic <sid>" :params="['sid=网易云音乐歌曲 ID']" permission="public" platforms="QQ 群聊 / QQ 私聊" />

此命令用于按歌曲 ID 获取音乐，仅在 QQ 群聊与 QQ 私聊中可用。<DocHint label="卡片开关" kind="detail">未启用音乐卡片时返回与 <CommandInline command="ncmusic info" /> 一致的歌曲详情，已启用时直接发送音乐卡片。</DocHint>

### `ncmusic info <sid>`

<CommandUsage usage="ncmusic info <sid>" :params="['sid=网易云音乐歌曲 ID']" permission="public" />

此命令用于查询歌曲详细信息，返回封面图片、歌曲链接、歌曲名称、歌曲 ID、歌手、专辑名称与专辑 ID。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~ncmusic info 1330348068' },
    {
      role: 'bot',
      lines: [
        'https://music.163.com/#/song?id=1330348068',
        {
          key: 'ncmusic.message.info',
          params: {
            name: '起风了',
            id: '1330348068',
            artists: '买辣椒也用券',
            album: '起风了',
            album_id: '74715426',
          },
        },
      ],
    },
    { role: 'divider', text: '歌曲不存在' },
    { role: 'user', text: '~ncmusic info 999999999999' },
    { role: 'bot', key: 'ncmusic.message.info.not_found' },
  ]"
/>
