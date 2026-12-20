# mod-dl

此模块用于按名称同时搜索 CurseForge 与 Modrinth 平台的 Mod，并按游戏版本提供下载链接与文件名。

## 命令

### `mod-dl`

<CommandUsage usage="mod-dl <mod_name> [<version>]" :params="['mod_name=Mod 名称，作为搜索关键词', 'version=游戏版本号，如 1.20.1']" permission="public" :aliases="['mod_dl', 'moddl']" />

此命令按 Mod 名称同时搜索 CurseForge 与 Modrinth，以编号列表引导选择目标 Mod 与游戏版本后返回下载链接与文件名。<DocHint label="版本参数规则" kind="rule" text="`<version>` 符合 `x.y.z`、`x.y` 或快照格式（例如 `24w14a`）时按该版本筛选，否则并入 Mod 名称一同搜索。" /><DocHint label="列表上限" kind="limit" text="2 个站点各获取最多 10 条结果，CurseForge 在前，Modrinth 在后。\n其中一站点无结果时展示为“无”，均无结果时返回未找到结果的提示。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~mod-dl sodium' },
    {
      role: 'bot',
      lines: [
        { key: 'mod_dl.message.curseforge.result' },
        '1. Sodium',
        { key: 'mod_dl.message.modrinth.result' },
        '2. Sodium',
        { key: 'mod_dl.message.prompt' },
      ],
      hint: { label: '输入校验', kind: 'detail', text: '回复非数字或编号超出范围时返回对应错误提示并结束查询。' },
    },
    { role: 'user', text: '2' },
    {
      role: 'bot',
      lines: [
        { key: 'mod_dl.message.version' },
        '1.21.4',
        '1.21.1',
        '1.20.4',
        { key: 'mod_dl.message.version.prompt' },
      ],
      hint: { label: '版本不存在', kind: 'rule', text: '命令指定 `<version>` 但未在候选列表中时返回未找到指定版本的提示。\n未指定版本而回复不存在的版本号时，CurseForge 返回未找到指定版本的提示，Modrinth 直接结束当前会话。' },
    },
    { role: 'user', text: '1.21.1' },
    {
      role: 'bot',
      lines: [
        'fabric neoforge',
        { parts: [{ key: 'mod_dl.message.download_url' }, 'https://cdn.modrinth.com/data/AANobbMI/versions/mc1.21.1-0.6.5/sodium-fabric-0.6.5%2Bmc1.21.1.jar'] },
        { parts: [{ key: 'mod_dl.message.filename' }, 'sodium-fabric-0.6.5+mc1.21.1.jar'] },
      ],
      hint: { label: '首行差异', kind: 'detail', text: 'Modrinth 结果额外附带加载器列表，CurseForge 结果额外附带文件支持的游戏版本。' },
    },
    { role: 'divider', text: '无匹配结果与编号错误' },
    { role: 'user', text: '~mod-dl nonexistentmodxyz' },
    { role: 'bot', key: 'mod_dl.message.not_found' },
    { role: 'user', text: 'abc' },
    { role: 'bot', key: 'mod_dl.message.invalid.non_digital' },
    { role: 'user', text: '99' },
    { role: 'bot', key: 'mod_dl.message.invalid.out_of_range' },
  ]"
/>
