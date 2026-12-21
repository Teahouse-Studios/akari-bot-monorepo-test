---
order: 22
---

# database

此模块用于在开发模式下直接操作数据库以辅助调试与排查故障，常规模式下不加载。模块级权限为超级用户。

## 表结构查询

### `database model`

<CommandUsage usage="database model" permission="superuser" :aliases="['db model']" />

列出 core 与各模块注册的数据表名。

### `database field`

<CommandUsage usage="database field <model> [--legacy]" :params="['model=数据表名']" permission="superuser" :options="[{flag: '--legacy', desc: '强制使用文本模式'}]" :aliases="['db field']" />

列出指定数据表中每个字段的名称、类型以及是否允许为空。<DocHint kind="detail" label="输出格式" text="默认渲染为图片表格，平台不支持图片或指定 `--legacy` 时以文本表格展示。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~database field TargetInfo --legacy' },
    {
      role: 'bot',
      lines: [
        '+---------+-------------+----------+',
        '| field   | type        | nullable |',
        '+=========+=============+==========+',
        '| id      | IntField    | False    |',
        '| target  | CharField   | False    |',
        '| modules | JSONField   | False    |',
        '+---------+-------------+----------+',
      ],
      hint: { label: '图片表格', kind: 'detail', text: '省略 `--legacy` 且平台支持图片时，渲染为图片表格。' },
    },
  ]"
/>

## SQL 执行

### `database exec`

<CommandUsage usage="database exec <sql> [-p <page>] [--legacy]" :params="['sql=要执行的 SQL 语句', 'page=结果页码，每页 10 行']" permission="superuser" :options="[{flag: '-p', desc: '指定页码，每页 10 行'}, {flag: '--legacy', desc: '强制使用文本模式'}]" :aliases="['db exec']" />

执行 SQL 语句并返回查询结果或受影响行数。<DocHint kind="detail" label="分页规则" text="`SELECT` 查询按每页 10 行展示，页码超出范围时采用最接近的有效页码。" /><DocHint kind="detail" label="输出格式" text="默认渲染为图片表格，平台不支持图片或指定 `--legacy` 时以文本表格展示。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~database exec &quot;SELECT id, target FROM target_info&quot; -p 2 --legacy' },
    {
      role: 'bot',
      lines: [
        '+----+------------------+',
        '| id | target           |',
        '+====+==================+',
        '| 11 | QQ|Group|100001  |',
        '| 12 | QQ|Group|100002  |',
        '+----+------------------+',
        { key: 'core.message.database.pages', params: { page: 2, total_pages: 3, data_count: 25 } },
      ],
      hint: { label: '选项效果', kind: 'detail', text: '`-p 2` 跳转至第 2 页，`--legacy` 强制以文本表格展示。' },
    },
  ]"
/>
