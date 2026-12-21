# Matrix 配置项

本文整理了 Matrix 适配器的配置项与填写注意事项。

## 公开配置

<ModuleConfigFields table="bot_matrix" instance="matrix" />

## 密钥配置

<ModuleConfigFields table="bot_matrix_secret" />

## 说明

- `matrix_device_id` 与 `matrix_token` 必须来自同一登录会话。两者不一致时无法恢复登录。
- `matrix_homeserver` 末尾包含斜杠时可能触发 `M_UNRECOGNIZED` 错误。
- `matrix_megolm_backup_passphrase` 为空时会跳过密钥备份导出。长度不超过 10 个字符时，启动日志会提示该密码短语不安全。
- 同步状态与密钥备份保存在 `data/private/matrix/matrix_store/` 目录中。
