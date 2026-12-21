# Telegram 适配器

通过 Telegram 适配器，机器人可以接入 Telegram 的私聊、群组、超级群组与频道。

## 平台概述

适配器通过 Telegram Bot API 长轮询接收更新，无需公网地址或本机监听端口。

消息按聊天类型区分场景，支持文本、图片、音频、视频与文档。按钮回调与行内查询均作为命令处理。

## 安装

在实例目录中执行：

```sh
akaribot module add akari-bot-adapter-telegram
```

将 `bot_telegram.enable` 设为 `true` 后，守护进程会在启动时加载并运行它。

## 配置

完整配置字段与默认值参见[配置项](config.md)。 <DocHint label="文件位置" kind="detail" text="默认值保存在 `config/global/bot_telegram.global.toml`。\n修改配置或填写密钥请编辑 `config/bot_telegram.toml`。" /> <DocHint label="多实例" kind="tip" text="需要多个实例时，执行 `akaribot adapter instance add telegram <实例 ID>`，会生成独立配置文件 `config/bot_telegram-<实例 ID>.toml`。" />

以下示例通过 CLI 启用适配器并设置机器人令牌：

```sh
akaribot config set enable true --table bot_telegram
akaribot config set telegram_token <令牌> --table bot_telegram_secret
```

## 必填信息

配置机器人接入时涉及以下字段：

- `telegram_token`：通过 BotFather 创建机器人后获取。
- `telegram_api_url`：使用自建 Bot API 服务时填写，作为 API 基础地址。使用官方服务时可不填写。

在群组中使用前，先将机器人加入目标群组，并授予读取消息、发送消息、删除消息与限制成员的权限。

## 平台能力

<AdapterCapabilities
  adapter="telegram"
  :notes="{
    image: { label: 'MIME 归类', kind: 'detail', text: '文档附件按多用途互联网邮件扩展（MIME）类型归入图片、音频或视频。' },
    audio: { label: 'MIME 归类', kind: 'detail', text: '文档附件按多用途互联网邮件扩展（MIME）类型归入图片、音频或视频。' },
    video: { label: 'MIME 归类', kind: 'detail', text: '文档附件按多用途互联网邮件扩展（MIME）类型归入图片、音频或视频。' },
    button: { label: '触发命令', kind: 'detail', text: '按钮回调与行内查询均可触发命令。' },
    manage: { label: '管理范围', kind: 'detail', text: '群组管理支持禁止发言、踢出与封禁。' },
  }"
/>

## 会话规则

- 私聊的目标前缀为 `Telegram|Private`，群组为 `Telegram|Group`，超级群组为 `Telegram|Supergroup`，频道为 `Telegram|Channel`。
- 私聊中无需 `@` 机器人。其他聊天场景是否必须 `@` 机器人，由 core 的 `config.mention_required` 控制。 <DocHint label="忽略来源" kind="detail" text="以匿名管理员或频道身份发送的消息均缺少用户来源，适配器直接忽略。" />

## 外部依赖

- Telegram Bot API，或通过 `telegram_api_url` 指定的自建 Bot API 服务。
<!-- @include: @/_snippets/adapter-proxy.md -->
