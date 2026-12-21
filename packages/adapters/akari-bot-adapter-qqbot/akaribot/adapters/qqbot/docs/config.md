# QQ 机器人（官方）配置项

本文整理了 QQ 机器人（官方）适配器的配置项与填写注意事项。

## 公开配置

<ModuleConfigFields
  table="bot_qqbot"
  instance="qqbot"
  :notes="{
    qq_bot_appid: { label: '多实例去重', kind: 'detail', text: '2 个实例的 `qq_bot_appid` 与 `qq_bot_secret` 均相同时视为同一机器人账号，守护进程据此检测重复配置。' },
    qq_use_markdown: { label: '生效范围', kind: 'limit', text: '控制群聊与私聊中的 Markdown 渲染、按钮、操作文本与消息节点。服务器频道始终以纯文本发送。' },
    qq_use_webhook: { label: 'TLS 代理', kind: 'tip', text: 'Webhook 模式提供 HTTP 监听。需要 HTTPS 时，由反向代理处理 TLS 加密。' },
  }"
  :hints="[
    { label: '回应表情', kind: 'tip', text: '回应表情 ID 参见 [QQ 开放平台表情文档](https://bot.q.qq.com/wiki/develop/api-v2/openapi/emoji/model.html#Emoji)。' },
  ]"
/>

## 密钥配置

<ModuleConfigFields table="bot_qqbot_secret" />
