# QQ 机器人（官方）适配器

通过 QQ 机器人（官方）适配器，机器人可以接入 QQ 开放平台的群聊、私聊与服务器频道。

## 平台概述

适配器使用 AppID 与 AppSecret 登录 QQ 开放平台。默认通过 WebSocket 网关接收事件，也可以启用 Webhook 模式，由平台通过回调推送事件。

会话分为群聊、好友单聊（C2C）、服务器频道与频道私聊。适配器启动时会按默认语言同步全局菜单与命令面板。

## 安装

在实例目录中执行：

```sh
akaribot module add akari-bot-adapter-qqbot
```

将 `bot_qqbot.enable` 设为 `true` 后，守护进程会在启动时加载并运行它。

## 配置

完整配置字段与默认值参见[配置项](config.md)。 <DocHint label="文件位置" kind="detail" text="默认值保存在 `config/global/bot_qqbot.global.toml`。\n修改配置或填写密钥请编辑 `config/bot_qqbot.toml`。" /> <DocHint label="多实例" kind="tip" text="需要多个实例时，执行 `akaribot adapter instance add qqbot <实例 ID>`，会生成独立配置文件 `config/bot_qqbot-<实例 ID>.toml`。" />

## 必填信息

- `qq_bot_appid`：在 QQ 开放平台的机器人管理页获取的 AppID。
- `qq_bot_secret`：与 `qq_bot_appid` 对应的 AppSecret。2 项共同确定 1 个机器人账号。

## 服务监听

仅在 `qq_use_webhook = true` 时启动 HTTP 监听。默认值来自 `config/global/bot_qqbot.global.toml`，可在 `config/bot_qqbot.toml` 中覆盖。

相关配置项：

- `qq_webhook_host`：监听地址（默认 `0.0.0.0`）。
- `qq_webhook_port`：监听端口（默认 `8080`）。
- `qq_webhook_path`：回调路径（默认 `/`），需要与开放平台配置的回调地址一致。

Webhook 模式下由平台通过 HTTP 回调推送事件。 <DocHint label="HTTPS" kind="rule" text="适配器提供 HTTP 服务，公网访问由反向代理处理 HTTPS 加密。" />

## 平台能力

<AdapterCapabilities
  adapter="qqbot"
  :notes="{
    markdown: { label: '频道限制', kind: 'limit', text: 'Markdown、Markdown 扩展、按钮交互、操作文本与消息节点在运行时由 `qq_use_markdown` 控制。\n服务器频道始终按纯文本发送。\n启用 Markdown 后仍可在会话中停用渲染，停用时按钮、操作文本与消息节点同步停用。' },
    typing: { label: '按场景呈现', kind: 'detail', text: '服务器频道为触发消息添加回应表情。\nC2C 单聊调用平台原生输入状态接口。\n群聊超时未回复时发送临时提示消息，处理完成后自动撤回。' },
  }"
  :hints="[
    { label: '权限组', kind: 'limit', text: '权限组仅在服务器频道中可用。' },
  ]"
/>

## 会话规则

- 群聊的目标前缀是 `QQBot|Group`，C2C 单聊是 `QQBot|C2C`，服务器频道是 `QQBot|Guild`，频道私聊是 `QQBot|Direct`。
- 机器人始终会处理群聊中 `@` 机器人的消息。 <DocHint label="消息权限" kind="detail" text="仅 `@` 模式禁用 RSS 与全量读取。`qq_private_bot = true` 可订阅频道全量消息。" /> <DocHint label="消息去重" kind="detail" text="适配器按目标与消息 ID 对重复投递的消息去重。" />

## 外部依赖

- QQ 开放平台 API 与事件推送。
- 可选 S3 兼容对象存储。Markdown 图片上传失败时，改用对象存储生成的公开访问链接。
- Webhook 模式需要可从公网访问的 HTTPS 反向代理。
<!-- @include: @/_snippets/adapter-proxy.md -->
