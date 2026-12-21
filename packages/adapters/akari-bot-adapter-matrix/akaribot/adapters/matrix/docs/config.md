# Matrix 配置项

本文整理了 Matrix 适配器的配置项与填写注意事项。

## 公开配置

<ModuleConfigFields
  table="bot_matrix"
  instance="matrix"
  :notes="{
    matrix_homeserver: { label: '格式注意', kind: 'limit', text: '末尾包含斜杠时可能触发 `M_UNRECOGNIZED` 错误。' },
  }"
  :hints="[
    { label: '本地存储', kind: 'detail', text: '同步状态与密钥备份保存在 `data/private/matrix/matrix_store/` 目录中。' },
  ]"
/>

## 密钥配置

<ModuleConfigFields
  table="bot_matrix_secret"
  :notes="{
    matrix_device_id: { label: '会话一致', kind: 'limit', text: '必须与 `matrix_token` 来自同一登录会话，不一致时无法恢复登录。' },
    matrix_megolm_backup_passphrase: { label: '空值与长度', kind: 'detail', text: '为空时跳过密钥备份导出。长度不超过 10 个字符时，启动日志会提示该密码短语不安全。' },
  }"
/>
