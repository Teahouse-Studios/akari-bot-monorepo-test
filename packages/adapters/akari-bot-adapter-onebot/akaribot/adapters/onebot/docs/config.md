# OneBot 配置项

本文整理了 OneBot 适配器的配置项与填写注意事项。

## 公开配置

<ModuleConfigFields
  table="bot_onebot"
  instance="onebot"
  :notes="{
    qq_host: { label: '监听格式', kind: 'detail', text: '仅填写 `host:port`，无需添加协议前缀。\n反向 WebSocket 可用路径为 `/ws`、`/ws/event` 与 `/ws/api`。' },
  }"
  :hints="[
    { label: '回应表情', kind: 'tip', text: '回应表情 ID 参见 [QQ 开放平台表情文档](https://bot.q.qq.com/wiki/develop/api-v2/openapi/emoji/model.html#Emoji)。' },
  ]"
/>

## 密钥配置

<ModuleConfigFields table="bot_onebot_secret" />
