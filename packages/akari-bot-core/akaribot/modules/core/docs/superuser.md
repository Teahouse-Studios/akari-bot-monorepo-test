---
order: 14
---

# superuser

> “权力导致腐败，绝对的权力导致绝对的腐败。”——阿克顿勋爵
>
> 超级用户权限覆盖实例内全部管理命令与敏感操作，授予权限前请谨慎核对目标用户身份。

维护机器人的超级用户名单，命令仅限超级用户执行。

## 超级用户管理

### `superuser add`

<CommandUsage usage="superuser add <user>" :params="['user=带平台前缀的用户完整 ID']" permission="superuser" :aliases="['su add']" />

将指定用户设置为超级用户。<DocHint kind="rule" label="建档确认" text="数据库中尚无该用户的 Union 记录时，机器人会先请求确认再创建。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~superuser add QQ|284719305' },
    { role: 'bot', key: 'core.message.superuser.add.success', params: { sender: 'QQ|284719305' } },
  ]"
/>

### `superuser remove`

<CommandUsage usage="superuser remove <user>" :params="['user=带平台前缀的用户完整 ID']" permission="superuser" :aliases="['su remove']" />

撤销指定用户的超级用户身份。<DocHint kind="rule" label="自移除" text="撤销本人身份时要求输入确认内容。" /><DocHint kind="detail" label="基础名单" text="`config.toml` 中的 `base_superuser` 在启动时写入数据库，仅可通过配置文件维护。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~superuser remove QQ|284719305' },
    { role: 'bot', key: 'core.message.superuser.remove.success', params: { sender: 'QQ|284719305' } },
  ]"
/>
