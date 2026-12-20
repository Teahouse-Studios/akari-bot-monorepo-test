---
order: 42
---

# petal

此模块用于管理跨平台积分“花瓣”的查询、每日签到、转账与红包发放。<DocHint kind="limit" label="加载条件" text="仅在 `enable_petal` 为 `true` 时加载。" />

## 余额查询

### `petal`

<CommandUsage :usage="['petal', 'petal [<user>]']" :params="['user=带平台前缀的用户完整 ID']" permission="public" :aliases="['petals']" />

查询自己或指定用户的花瓣数量。<DocHint kind="rule" label="权限要求" text="省略用户参数查询自身，指定用户需要超级用户权限。" /><DocHint kind="detail" label="自动建档" text="数据库中尚无该用户的 Union 记录时，机器人会先请求确认再创建。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~petal' },
    { role: 'bot', key: 'core.message.petal.self', params: { petal: 42 } },
  ]"
/>

## 每日签到

### `petal sign`

<CommandUsage usage="petal sign" permission="public" :aliases="['sign', 'petals sign']" />

执行每日签到并获取花瓣。<DocHint kind="rule" label="开关"><CommandInline command="setup sign false" /> 可停用当前场景的签到功能。</DocHint>

<ChatExample
  :messages="[
    { role: 'user', text: '~petal sign' },
    {
      role: 'bot',
      lines: [
        { key: 'core.message.petal.sign.success' },
        { key: 'petal.message.gained.success', params: { amount: 7 } },
      ],
    },
    { role: 'user', text: '~petal sign' },
    { role: 'bot', key: 'core.message.petal.sign.already', hint: { kind: 'detail', label: '其他提示', text: '当日已签到返回此提示，场景停用签到时返回停用提示。' } },
  ]"
/>

## 花瓣转账

### `petal give`

<CommandUsage usage="petal give <petal> <user>" :params="['petal=转账的花瓣数量', 'user=带平台前缀的用户完整 ID']" permission="public" :aliases="['petals give']" />

向同一实例内的其他用户转账花瓣。<DocHint kind="rule" label="参数限制" text="目标 ID 必须包含平台前缀且与当前会话的 `client_name` 一致。\n目标不可为发送者自身，数量小于或等于 0 时返回错误提示。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~petal give 5 QQ|519402863' },
    { role: 'bot', key: 'core.message.petal.give.confirm', params: { give_petal: 5, sender: 'QQ|519402863' }, hint: { kind: 'rule', label: '二次确认', text: '执行前必须确认，回复“是”后完成转账。' } },
    { role: 'user', text: '是' },
    { role: 'bot', key: 'core.message.petal.give.success', params: { give_petal: 5, sender: 'QQ|519402863', petal: 42 } },
  ]"
/>

## 管理操作

### `petal modify`

<CommandUsage usage="petal modify <petal> [<user>]" :params="['petal=增减的花瓣数量，负数表示扣除', 'user=带平台前缀的用户完整 ID']" permission="superuser" :aliases="['petals modify']" />

增减指定用户的花瓣数量，负数表示扣除。<DocHint kind="detail" label="默认目标" text="省略用户参数时修改发送者自身。" /><DocHint kind="detail" label="自动建档" text="数据库中尚无该用户的 Union 记录时，机器人会先请求确认再创建。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~petal modify -10' },
    { role: 'bot', key: 'core.message.petal.modify.self', params: { add_petal: -10, petal: 32 } },
  ]"
/>

### `petal clear`

<CommandUsage usage="petal clear [<user>]" :params="['user=带平台前缀的用户完整 ID']" permission="superuser" :aliases="['petals clear']" />

此命令用于将花瓣清零。省略用户参数时，清空发送者自身的花瓣。

<ChatExample
  :messages="[
    { role: 'user', text: '~petal clear' },
    { role: 'bot', key: 'core.message.petal.clear.self' },
  ]"
/>

## 花瓣红包

### `petal bud send`

<CommandUsage usage="petal bud send <petal> <count> <passcode>" :params="['petal=红包的花瓣总额', 'count=红包份数', 'passcode=领取口令']" permission="public" :aliases="['petals bud send']" />

发放花瓣红包（机器人消息中称为“花苞”）。<DocHint kind="rule" label="发放校验" text="总额不可小于份数。口令重复时会退回已扣除的花瓣。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~petal bud send 30 3 布丁' },
    { role: 'bot', key: 'core.message.petal.bud.send.confirm', params: { total: 30, count: 3, code: '布丁' }, hint: { kind: 'rule', label: '二次确认', text: '`<petal>` 为总额，`<count>` 为份数，`<passcode>` 为领取口令。\n回复“是”后发出。' } },
    { role: 'user', text: '是' },
    { role: 'bot', key: 'core.message.petal.bud.send.success', params: { total: 30, count: 3, id: 'K7QX2M9F', cmd: '~petal bud 布丁' }, hint: { kind: 'detail', label: '返回内容', text: '执行成功时返回红包 ID 与领取命令。' } },
  ]"
/>

### `petal bud`

<CommandUsage usage="petal bud <passcode>" :params="['passcode=领取口令']" permission="public" :aliases="['petals bud']" />

此命令用于通过口令领取红包，返回领取结果与获取的花瓣数量。

<ChatExample
  :messages="[
    { role: 'user', text: '~petal bud 布丁' },
    {
      role: 'bot',
      lines: [
        { key: 'core.message.petal.bud.receive.success' },
        { key: 'petal.message.gained.success', params: { amount: 10 } },
      ],
    },
  ]"
/>

### `petal bud info`

<CommandUsage usage="petal bud info <id>" :params="['id=红包 ID']" permission="public" :aliases="['petals bud info']" />

此命令用于查看红包的发送者、口令、总额、份数与领取记录。

<ChatExample
  :messages="[
    { role: 'user', text: '~petal bud info K7QX2M9F' },
    {
      role: 'bot',
      lines: [
        { key: 'core.message.petal.bud.info', params: { sender: 'QQ|284719305', code: '布丁', total: 30, claimed: 2, count: 3 } },
        { key: 'core.message.petal.bud.info.record', params: { sender: 'QQ|519402863', amount: 12 } },
        { key: 'core.message.petal.bud.info.record', params: { sender: 'QQ|392817460', amount: 10 } },
      ],
    },
  ]"
/>

### `petal bud release`

<CommandUsage usage="petal bud release" permission="superuser" :aliases="['petals bud release']" />

强制释放全部过期的花瓣红包（花苞）。<DocHint kind="detail" label="无过期项" text="无可释放的过期红包时返回提示信息。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~petal bud release' },
    { role: 'bot', key: 'core.message.petal.bud.release', params: { count: 2 } },
  ]"
/>

## 模块配置

<ModuleConfig table="config" />

花瓣相关配置项按用途分为 3 组：

- **获取开关**：`enable_get_petal` 控制是否允许获取花瓣。
- **单次限额**：`petal_gained_limit` 与 `petal_lost_limit` 限制单次增减上限。
- **签到奖励**：`petal_sign_min`、`petal_sign_max` 与 `petal_sign_rate` 控制每日签到的花瓣范围与倍率。

## 结算规则

定时任务按 `petal_reset_crontab` 执行周期结算。<DocHint kind="detail" label="默认值来源" text="默认值为 `0 0 1 * *`（每月 1 日），定义于 `config/global/config.global.toml`。" />

转账与红包要求目标用户属于同一平台，避免跨平台非正常获取。
