# KOOK 配置项

本文整理了 KOOK 适配器的配置项与默认值。

## 公开配置

<ModuleConfigFields table="bot_kook" instance="kook" />

## 密钥配置

<ModuleConfigFields
  table="bot_kook_secret"
  :notes="{
    kook_token: { label: '获取位置', kind: 'tip', text: '在 KOOK 开发者平台的机器人页面获取。' },
  }"
/>
