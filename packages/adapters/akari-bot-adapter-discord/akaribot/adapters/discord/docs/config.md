# Discord 配置项

本文整理了 Discord 适配器的配置项与默认值。

## 公开配置

<ModuleConfigFields table="bot_discord" instance="discord" />

## 密钥配置

<ModuleConfigFields
  table="bot_discord_secret"
  :notes="{
    discord_token: { label: '获取位置', kind: 'tip', text: '在 Discord 开发者门户（Discord Developer Portal）的 Bot 页面获取。' },
  }"
/>
