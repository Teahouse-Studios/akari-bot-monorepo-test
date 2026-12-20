# mkey

此模块用于计算任天堂系列主机的监护管理万能密码。提供主机类型、日期与确认代码即可计算密码，选择 Switch 时还需要提供主机 ID。

## 命令

### `mkey`

<CommandUsage usage="mkey <device> <month> <day> <inquiry_num> [<device_id>]" :params="['device=主机类型，如 3ds 或 switch', 'month=月份，取值 1 至 12', 'day=日期，取值 1 至 31', 'inquiry_num=6、8 或 10 位确认代码', 'device_id=Switch 的 16 位主机 ID']" permission="public" />

此命令用于按主机类型、日期与确认代码计算监护管理万能密码。<DocHint label="支持机型" kind="detail" text="`device` 不区分大小写，可选值包括 `3ds`（Nintendo 3DS）、`dsi`（Nintendo DSi）、`wii`（Wii）、`wiiu`（Wii U）与 `switch`（Nintendo Switch）。\n传入不支持的值时返回错误提示。" /><DocHint label="确认代码与密码长度" kind="rule" text="6 位确认代码仅适用于 Switch，计算得出 8 位密码。\n8 位确认代码仅适用于 3DS、DSi、Wii 与 Wii U，计算得出 5 位密码。\n10 位确认代码仅适用于 3DS、Wii U 与 Switch，在 3DS 与 Wii U 上得出 5 位密码，在 Switch 上得出 8 位密码。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~mkey 3ds 1 1 12345678' },
    { role: 'bot', key: 'mkey.message.result', params: { result: '64838' } },
    { role: 'divider', text: '常见参数校验' },
    { role: 'user', text: '~mkey switch 1 1 123456' },
    {
      role: 'bot',
      key: 'mkey.message.error.hal',
      hint: { label: 'Switch 主机 ID', kind: 'limit', text: '选择 `switch` 时必须提供 `device_id`，按 16 位十六进制字符串解析。缺少该参数时返回此提示。' },
    },
    { role: 'user', text: '~mkey 3ds 13 1 12345678' },
    {
      role: 'bot',
      key: 'mkey.message.error.date.month',
      hint: { label: '日期范围', kind: 'rule', text: '`month` 取值范围为 1 到 12，`day` 取值范围为 1 到 31，超出范围均返回对应错误提示。' },
    },
    { role: 'user', text: '~mkey 3ds 1 1 12345' },
    {
      role: 'bot',
      key: 'mkey.message.error.inquiry_num',
      hint: { label: '确认代码', kind: 'rule', text: '`inquiry_num` 必须为 6、8 或 10 位十进制数字，长度不符时返回此提示。' },
    },
  ]"
/>
