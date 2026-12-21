# OneBot 适配器

通过 OneBot 适配器，机器人可以借助反向 WebSocket 接入 QQ，处理群聊、私聊、好友请求与群内通知事件。

## 平台概述

适配器在本机启动 WebSocket 服务，由 OneBot 协议端反向连接。消息按 CQ 码或消息段解析。

除消息外，适配器还处理好友请求与群邀请，以及戳一戳、群消息表情点赞、机器人被禁止发言或移出群聊等通知事件。

## 安装

在实例目录中执行：

```sh
akaribot module add akari-bot-adapter-onebot
```

将 `bot_onebot.enable` 设为 `true` 后，守护进程会在启动时加载并运行它。

## 配置

完整配置字段与默认值参见[配置项](config.md)。 <DocHint label="文件位置" kind="detail" text="默认值保存在 `config/global/bot_onebot.global.toml`。\n修改配置或填写密钥请编辑 `config/bot_onebot.toml`。" /> <DocHint label="多实例" kind="tip" text="需要多个实例时，执行 `akaribot adapter instance add onebot <实例 ID>`，会生成独立配置文件 `config/bot_onebot-<实例 ID>.toml`。" />

## 服务监听

- 适配器按 `qq_host` 监听本机地址与端口。
- OneBot 协议端需要通过反向 WebSocket 连接，可用路径为 `/ws`、`/ws/event` 与 `/ws/api`。 <DocHint label="启动超时" kind="detail" text="服务启动超时时间为 120 秒。" />

## 平台能力

<AdapterCapabilities
  adapter="onebot"
  :notes="{
    reaction: { label: '表情点赞', kind: 'detail', text: '表情回应通过群消息表情点赞实现。' },
    typing: { label: '仅群聊', kind: 'limit', text: '输入状态仅在群聊中生效，通过添加回应表情或在部分协议端发送戳一戳表示正在处理。' },
    manage: { label: '管理范围', kind: 'detail', text: '群组管理支持禁止发言、踢出成员与管理员设置。' },
    handle_message_nodes: { label: '合并转发', kind: 'detail', text: '合并转发按消息节点处理。' },
  }"
  :hints="[
    { label: '运行开关', kind: 'detail', text: '链接管理与内容审核分别由 core 配置 `config.enable_urlmanager` 与 `config.enable_dirty_check` 控制。' },
  ]"
/>

## 会话规则

- 群聊的目标前缀为 `QQ|Group`，私聊的目标前缀为 `QQ|Private`。2 个前缀同属 `QQ` 客户端身份。
- 是否处理群临时会话由 `qq_enable_temp_session` 控制。
- 群聊是否必须 `@` 机器人由 core 的 `config.mention_required` 控制。
- 机器人默认忽略自身发送的消息。 <DocHint label="自身消息" kind="detail" text="启用 `qq_enable_listening_self_message` 后，机器人也会处理自身发送的消息。" />
- 对于好友请求与群邀请，适配器默认仅自动同意超级用户和信任用户发起的请求。 <DocHint label="自动审批" kind="detail" text="分别由 `qq_allow_approve_friend` 与 `qq_allow_approve_group_invite` 控制。" /> <DocHint label="事件处理" kind="detail" text="启用 `config.quick_confirm` 时，戳一戳可用于确认操作。启用 `config.enable_tos` 时记录违规。" />

## 外部依赖

- 兼容 OneBot 的协议端，需要配置为反向 WebSocket 模式。
<!-- @include: @/_snippets/adapter-proxy.md -->
