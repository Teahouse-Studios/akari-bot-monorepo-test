# 3dsdb

此模块可以在 Nintendo 3DS 应用清单中按名称或 Title ID 搜索应用信息，返回应用名称、应用唯一标识（UID）、Title ID、版本、大小、产品编号与发行商信息。

## 命令

### `3dsdb`

<CommandUsage usage="3dsdb <keywords>" :params="['keywords=应用名称或 Title ID']" permission="public" />

此命令用于在 3DS 应用清单中按关键词搜索应用信息，匹配的条目按原始字段逐行展示。<DocHint label="匹配规则" kind="rule" text="关键词全部为数字时按 `TitleID` 匹配子串，包含非数字字符时按应用名称匹配子串（不区分大小写）。\n清单覆盖日版、台版、韩版、美版与欧版。" /><DocHint label="输出字段" kind="detail" text="每个条目按清单原始值展示 `Name`、`UID`、`TitleID`、`Version`、`Size`、`Product Code` 与 `Publisher`。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~3dsdb 000400000008C400' },
    {
      role: 'bot',
      lines: [
        'Name: Tomodachi Life™',
        'UID: 50010000021615',
        'TitleID: 000400000008C400',
      ],
      hint: { label: '数量上限', kind: 'limit', text: '每次最多输出 10 条结果，达到上限时会在末尾附带缩小搜索范围的提示。' },
    },
    { role: 'divider', text: '结果过多与无匹配' },
    { role: 'user', text: '~3dsdb Mario' },
    { role: 'bot', key: 'threedsdb.message.limited_results' },
    { role: 'user', text: '~3dsdb nonexistentapp' },
    { role: 'bot', key: 'threedsdb.message.no_results' },
  ]"
/>
