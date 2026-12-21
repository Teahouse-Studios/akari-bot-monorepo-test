# Discord 适配器

通过 Discord 适配器，机器人可以接入 Discord 的服务器频道与私聊，同时处理表情回应与成员变动事件。

## 平台概述

适配器通过 Discord 机器人网关建立长连接。消息按频道划分场景，私聊会话标记为私密场景。

机器人启动时注册斜杠命令。用户在频道或私聊中使用斜杠命令时，机器人会按常规命令处理。

## 安装

在实例目录中执行：

```sh
akaribot module add akari-bot-adapter-discord
```

将 `bot_discord.enable` 设为 `true` 后，守护进程会在启动时加载并运行它。

## 配置

完整配置字段与默认值参见[配置项](config.md)。 <DocHint label="文件位置" kind="detail" text="默认值保存在 `config/global/bot_discord.global.toml`。\n修改配置或填写密钥请编辑 `config/bot_discord.toml`。" /> <DocHint label="多实例" kind="tip" text="需要多个实例时，执行 `akaribot adapter instance add discord <实例 ID>`，会生成独立配置文件 `config/bot_discord-<实例 ID>.toml`。" />

以下示例启用 Discord 适配器并设置机器人令牌：

```sh
akaribot config set enable true --table bot_discord
akaribot config set discord_token <令牌> --table bot_discord_secret
```

## 必填信息

- `discord_token`：在 Discord 开发者门户（Discord Developer Portal）的 Bot 页面获取。
- 在 Discord 开发者门户的 Bot 页面启用 Message Content Intent 与 Server Members Intent。 <DocHint label="影响" kind="limit" text="未启用时，机器人无法接收消息正文与成员事件。" />
- 机器人需要读取频道、发送消息、管理消息以及添加表情回应的权限。

## 平台能力

<AdapterCapabilities
  adapter="discord"
  :notes="{
    image: { label: '附件收发', kind: 'detail', text: '入站附件按媒体类型转换为图片、音频或视频元素，出站以附件形式发送。' },
    audio: { label: '附件收发', kind: 'detail', text: '入站附件按媒体类型转换为图片、音频或视频元素，出站以附件形式发送。' },
    video: { label: '附件收发', kind: 'detail', text: '入站附件按媒体类型转换为图片、音频或视频元素，出站以附件形式发送。' },
    reaction: { label: '触发命令', kind: 'detail', text: '用户添加表情回应时可触发命令处理。' },
    manage: { label: '管理范围', kind: 'detail', text: '群组管理支持禁止发言、踢出与封禁。' },
  }"
/>

## 会话规则

会话与事件目标前缀：

- 服务器频道：`Discord|Channel`。
- 私聊：`Discord|DM|Channel`。
- 服务器事件：`Discord|Guild`。

消息触发规则：

私聊无需 `@` 机器人。频道消息是否必须 `@` 机器人，由 core 配置 `config.mention_required` 控制。 <DocHint label="过滤规则" kind="detail" text="机器人忽略自身和其他机器人发送的消息。" />

## 外部依赖

- Discord API 与网关。
<!-- @include: @/_snippets/adapter-proxy.md -->
