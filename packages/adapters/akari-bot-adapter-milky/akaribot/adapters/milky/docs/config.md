# Milky 配置项

本文整理了 Milky 适配器的配置项与填写注意事项。

## 公开配置

<ModuleConfigFields
  table="bot_milky"
  instance="milky"
  :notes="{
    qq_host: { label: '地址规范化', kind: 'detail', text: '适配器会自动移除末尾斜杠，并在未填写协议前缀时补全 `http://`。' },
  }"
  :hints="[
    { label: '回应表情', kind: 'tip', text: '回应表情 ID 参见 [QQ 开放平台表情文档](https://bot.q.qq.com/wiki/develop/api-v2/openapi/emoji/model.html#Emoji)。' },
  ]"
/>

## 密钥配置

<ModuleConfigFields table="bot_milky_secret" />
