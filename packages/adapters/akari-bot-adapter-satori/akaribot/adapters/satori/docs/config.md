# Satori 配置项

本文整理了 Satori 适配器的配置项与填写注意事项。

## 公开配置

<ModuleConfigFields
  table="bot_satori"
  instance="satori"
  :notes="{
    satori_host: { label: '地址格式', kind: 'detail', text: '仅填写主机名或 IP 地址，无需包含协议前缀与端口。是否使用 TLS 由 `satori_secure` 控制。' },
    satori_path: { label: '自动补全', kind: 'detail', text: '缺少前导斜杠时适配器会自动补全，为空时连接服务端根路径。' },
    satori_timeout: { label: '作用范围', kind: 'detail', text: '同时作用于 API 请求与媒体上传，单位为秒。' },
    satori_admin_roles: { label: '匹配规则', kind: 'detail', text: '按角色 ID 或角色名称比对且不区分大小写，匹配的成员按平台原生管理员处理。' },
  }"
  :hints="[
    { label: '回应范围', kind: 'limit', text: '仅当 `satori_typing_emoji` 或 `satori_limited_emoji` 非空时，才会在群聊的触发消息上添加回应表情。' },
  ]"
/>

## 密钥配置

<ModuleConfigFields
  table="bot_satori_secret"
  :notes="{
    satori_token: { label: '鉴权发送', kind: 'detail', text: '服务端启用鉴权时必须与服务端一致，仅在非空时随请求发送。' },
  }"
/>
