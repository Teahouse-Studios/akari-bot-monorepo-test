# mcplayer

此模块可以按玩家名称或 UUID 查询 Minecraft：Java 版玩家信息，返回名称、UUID、NameMC 链接，以及皮肤、渲染图与披风图片。

## 命令

### `mcplayer`

<CommandUsage usage="mcplayer <username_or_uuid>" :params="['username_or_uuid=玩家名或 UUID']" permission="public" :aliases="['namemc']" />

此命令用于按玩家名称或 UUID 查询玩家的名称、UUID、NameMC 链接，以及全身渲染图与原始皮肤图片。<DocHint label="UUID 解析" kind="rule" text="参数长度为 32 个字符时按无连字符 UUID 处理，长度为 36 个字符且含 4 个连字符时移除连字符后查询，其余输入按玩家名称解析。" /><DocHint label="披风与回退" kind="detail" text="若玩家拥有披风，结果会附带披风图片。\n图片获取失败时仅返回名称、UUID 与 NameMC 链接。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~mcplayer Notch' },
    {
      role: 'bot',
      lines: [
        'Notch (069a79f444e94726a5befca90e38aaf5)',
        'https://namemc.com/profile/Notch',
        '![渲染图](mcplayer-render.png){natural}',
        '![皮肤](mcplayer-skin.png){natural}',
      ],
    },
    { role: 'divider', text: '查询失败' },
    { role: 'user', text: '~mcplayer ThisPlayerDoesNotExist999' },
    {
      role: 'bot',
      key: 'mcplayer.message.not_found',
      params: { player: 'ThisPlayerDoesNotExist999' },
      hint: { label: '失败条件', kind: 'limit', text: '玩家不存在，或无法解析输入的参数时返回此提示。' },
    },
  ]"
/>
