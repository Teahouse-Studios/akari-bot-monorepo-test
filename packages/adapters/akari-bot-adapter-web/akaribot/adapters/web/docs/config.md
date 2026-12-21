# Web 控制台配置项

本文整理了 Web 控制台的配置字段与默认值。

## 公开配置

<ModuleConfigFields
  table="bot_web"
  instance="web"
  :notes="{
    web_port: { label: '端口回退', kind: 'detail', text: '端口被占用时向后逐个尝试，最多尝试 100 个端口。均不可用时进程退出。' },
  }"
  :hints="[
    { label: '心跳参数', kind: 'detail', text: '心跳相关配置通过 `/api/init` 提供给 WebUI。' },
  ]"
/>

## 密钥配置

<ModuleConfigFields
  table="bot_web_secret"
  :notes="{
    allow_origins: { label: '列表语法', kind: 'detail', text: '与 `forwarded_allow_ips` 均使用 TOML 列表语法，例如 `[&quot;https://example.com&quot;]`。' },
    jwt_secret: { label: '修改影响', kind: 'limit', text: '修改后会使已签发的访问令牌全部失效。' },
  }"
/>
