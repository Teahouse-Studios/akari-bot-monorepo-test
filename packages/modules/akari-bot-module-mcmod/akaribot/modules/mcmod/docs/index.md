# mcmod

此模块用于查询 MC 百科（mcmod.cn）的 Mod 条目，返回首条搜索结果的名称、链接与简介。

## 命令

### `mcmod`

<CommandUsage usage="mcmod <mod_name>" :params="['mod_name=Mod 名称或无歧义缩写']" permission="public" />

此命令用于按 Mod 名称或无歧义缩写查询 MC 百科条目，返回首条搜索结果的名称、链接与简介。<DocHint label="结果范围" kind="limit" text="仅返回首条匹配结果。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~mcmod JEI' },
    {
      role: 'bot',
      lines: [
        'JEI物品管理器 (Just Enough Items)',
        'https://www.mcmod.cn/class/459.html',
        '用于查看物品与方块的合成配方及相关用途。',
      ],
    },
    { role: 'divider', text: '无匹配条目' },
    { role: 'user', text: '~mcmod notexistmodname' },
    {
      role: 'bot',
      key: 'mcmod.message.not_found',
      hint: { label: '失败回退', kind: 'detail', text: '无匹配条目或页面获取失败时均返回此提示。' },
    },
  ]"
/>

### `mcmod details`

<CommandUsage usage="mcmod details <content>" :params="['content=物品、方块或实体的 ID 或名称']" permission="public" :aliases="['moddetails']" />

此命令用于按物品、方块或实体的 ID 或准确名称查询所属的 MC 百科条目，返回首条搜索结果的名称、链接与简介。<DocHint label="结果范围" kind="limit" text="仅返回首条匹配结果。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~mcmod details 机械动力 齿轮' },
    {
      role: 'bot',
      lines: [
        '齿轮 (Cogwheel)',
        'https://www.mcmod.cn/item/300798.html',
        '机械动力 Mod 中的基础传动部件，用于传递旋转动力。',
      ],
    },
  ]"
/>
