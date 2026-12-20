# KOOK 适配器

通过 KOOK 适配器，机器人可以接入 KOOK 开放平台的服务器频道与私聊，并接收成员变动事件。

## 平台概述

适配器通过 KOOK 开放平台网关建立长连接。消息来自服务器频道或私聊，频道消息按 KOOK Markdown（KMD）解析。

服务器成员的加入和退出事件由网关推送。

## 安装

在实例目录中执行：

```sh
akaribot module add akari-bot-adapter-kook
```

将 `bot_kook.enable` 设为 `true` 后，守护进程会在启动时加载并运行它。

## 配置

<ModuleConfig table="bot_kook" secret instance="kook" />

公开配置表 `bot_kook` 包含以下字段：

<ModuleConfigFields table="bot_kook" />

密钥配置表 `bot_kook_secret` 包含以下字段：

<ModuleConfigFields table="bot_kook_secret" />

以下为启用适配器并设置机器人令牌的命令示例：

```sh
akaribot config set enable true --table bot_kook
akaribot config set kook_token <令牌> --table bot_kook_secret
```

## 必填信息

- `kook_token`：在 KOOK 开发者平台的机器人页面获取。

使用前先将机器人邀请至目标服务器，并授予读取消息、发送消息与撤回消息的权限。

## 平台能力

<AdapterCapabilities adapter="kook" />

说明：

- 出站支持发送图片、音频与视频，入站仅处理文本与图片。
- 消息按 KMD 格式渲染，链接按 Markdown 格式发送。
- 频道与私聊的表情回应事件均可触发命令处理。 <DocHint label="内容审核" kind="detail" text="发送前的内容审核由 core 配置 `config.enable_dirty_check` 控制。" />

## 会话规则

- 服务器频道的目标前缀是 `KOOK|Group`。
- 私聊的目标前缀是 `KOOK|Person`。
- 服务器事件的目标前缀是 `KOOK|Guild`。

私聊无需 `@` 机器人。频道消息是否必须 `@` 机器人由 core 配置 `config.mention_required` 控制。

## 外部依赖

- KOOK 开放平台 API 与网关。
<!-- @include: @/_snippets/adapter-proxy.md -->
