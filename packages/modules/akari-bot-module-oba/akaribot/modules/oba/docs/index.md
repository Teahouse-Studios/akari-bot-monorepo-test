# oba

此模块可以查询 OpenBMCLAPI 的实时仪表盘、节点排行榜与赞助商信息，也可以按名称搜索节点。数据来自公开接口。

## 命令

### `oba status`

<CommandUsage usage="oba status" permission="public" />

此命令用于获取 OpenBMCLAPI 实时仪表盘数据与最新版本。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~oba status' },
    {
      role: 'bot',
      lines: [
        {
          key: 'oba.message.status.detail',
          params: {
            current_nodes: 21,
            load: '65.86%',
            bandwidth: 4091,
            current_bandwidth: '2694.27',
            hits: 80938008,
            size: '16.40 TB',
          },
        },
        { key: 'oba.message.status.version', params: { version: '1.15.0@3e45349' } },
        { key: 'oba.message.query_time', params: { query_time: '2026 年 11 月 12 日 22:50:00' } },
      ],
      hint: { label: '无版本信息', kind: 'detail', text: '无法获取 OpenBMCLAPI 最新版本号时省略版本行。' },
    },
  ]"
/>

### `oba node`

<CommandUsage usage="oba node [<rank>]" :params="['rank=节点排名，从 1 开始']" permission="public" />

此命令用于获取指定排名节点的状态，省略排名时默认查询第 1 名。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~oba node' },
    {
      role: 'bot',
      lines: [
        {
          parts: [
            '🟩',
            {
              key: 'oba.message.node',
              params: {
                name: '大機機',
                id: '`6aaa9a7e835f5088b109e630`',
                size: '2.76 TB',
                hits: '13552970',
              },
            },
          ],
        },
        { key: 'oba.message.query_time', params: { query_time: '2026 年 11 月 12 日 22:50:00' } },
      ],
      hints: [
        { label: '状态方块', kind: 'detail', text: '绿色方块表示节点已启用，红色方块表示节点未启用。' },
        { label: '赞助商信息', kind: 'detail', text: '节点包含赞助商信息时，机器人会单独发送赞助商名称、网站与横幅图片。\n横幅发送失败时仅发送文字内容。' },
      ],
    },
    { role: 'divider', text: '排名小于 1 或超出排行榜范围' },
    { role: 'user', text: '~oba node 999' },
    { role: 'bot', key: 'oba.message.node.invalid' },
  ]"
/>

### `oba top`

<CommandUsage usage="oba top [<rank>]" :params="['rank=起始排名，从 1 开始']" permission="public" />

此命令用于从指定排名开始列出最多 10 个节点。<DocHint label="排名处理" kind="rule" text="省略排名时从第 1 名开始，排名小于 1 时按第 1 名处理。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~oba top' },
    {
      role: 'bot',
      lines: [
        {
          parts: [
            '🟩 | ',
            {
              key: 'oba.message.top',
              params: {
                rank: 1,
                name: '大機機',
                id: '`6aaa9a7e835f5088b109e630`',
                size: '2.76 TB',
                hits: '13552970',
                sponsor_name: { key: 'message.unknown' },
              },
            },
          ],
        },
        {
          parts: [
            '🟩 | ',
            {
              key: 'oba.message.top',
              params: {
                rank: 2,
                name: '小雞雞2',
                id: '`6aafa697344966d359faac8a`',
                size: '2.64 TB',
                hits: '12966384',
                sponsor_name: { key: 'message.unknown' },
              },
            },
          ],
        },
        { key: 'message.collapse', params: { amount: 10 } },
      ],
      hints: [
        { label: '状态方块', kind: 'detail', text: '绿色方块表示已启用，红色方块表示未启用。' },
        { label: '折叠提示', kind: 'detail', text: '列表末尾会附带折叠提示。' },
      ],
    },
  ]"
/>

### `oba search`

<CommandUsage usage="oba search <keyword>" :params="['keyword=节点或赞助商名称关键词']" permission="public" />

此命令用于按节点名称或赞助商名称搜索节点，以不区分大小写的正则表达式匹配关键词。<DocHint label="结果上限" kind="limit" text="展示格式与 `oba top` 一致，名次沿用完整排行榜位置。\n匹配结果超过 10 条时仅保留前 10 条并附带折叠提示。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~oba search 小雞雞' },
    {
      role: 'bot',
      parts: [
        '🟩 | ',
        {
          key: 'oba.message.top',
          params: {
            rank: 2,
            name: '小雞雞2',
            id: '`6aafa697344966d359faac8a`',
            size: '2.64 TB',
            hits: '12966384',
            sponsor_name: { key: 'message.unknown' },
          },
        },
      ],
    },
    { role: 'divider', text: '无匹配结果' },
    { role: 'bot', key: 'oba.message.search.not_found' },
  ]"
/>

### `oba sponsor`

<CommandUsage usage="oba sponsor" permission="public" />

此命令用于获取随机节点赞助商，发送赞助商名称、网站与横幅图片。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~oba sponsor' },
    {
      role: 'bot',
      key: 'oba.message.sponsor',
      params: {
        name: '才……才不是笨蛋大笨蛋！',
        url: '`https://up.sc.cn/link/S8PNWufk`',
      },
      hint: { label: '横幅回退', kind: 'rule', text: '横幅图片发送失败时仅发送文字内容，并附带与 Teahouse Studios 无从属关系的说明。' },
    },
  ]"
/>
