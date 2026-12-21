# Telegram 配置项

本文整理了 Telegram 适配器的配置项与默认值。

## 公开配置

<ModuleConfigFields
  table="bot_telegram"
  instance="telegram"
  :notes="{
    telegram_api_url: { label: '自建服务', kind: 'detail', text: '使用自建 Bot API 服务时填写基础地址，使用官方服务时可不填写。' },
  }"
/>

## 密钥配置

<ModuleConfigFields
  table="bot_telegram_secret"
  :notes="{
    telegram_token: { label: '获取位置', kind: 'tip', text: '通过 BotFather 创建机器人后获取。' },
  }"
/>
