# OneBot 配置项

本文整理了 OneBot 适配器的配置项与填写注意事项。

## 公开配置

<ModuleConfigFields table="bot_onebot" instance="onebot" />

## 密钥配置

<ModuleConfigFields table="bot_onebot_secret" />

## 说明

- 填写 `qq_host` 时仅使用 `host:port` 格式，无需添加协议前缀。
- 反向 WebSocket 的可用路径为 `/ws`、`/ws/event` 与 `/ws/api`。
<!-- @include: @/_snippets/qq-reaction-emoji.md -->
