# Satori 适配器

通过 Satori 适配器，机器人可以连接 Satori 服务端并接入多个聊天平台的群聊与私聊，具体消息与会话由服务端转接。

## 平台概述

适配器通过 WebSocket 连接 Satori 服务端，持续接收事件，并调用服务端接口发送消息。

消息内容按 Satori 消息元素解析与转换，图片、音频与视频会转换为对应的媒体元素。引用消息会保留为回复目标。

可用的平台取决于服务端登录的账号。同一服务端上的多个平台账号可同时在线。

## 安装

在实例目录中执行：

```sh
akaribot module add akari-bot-adapter-satori
```

将 `bot_satori.enable` 设为 `true` 后，守护进程会在启动时加载并运行它。

## 配置

完整配置字段与默认值参见[配置项](config.md)。 <DocHint label="文件位置" kind="detail" text="默认值保存在 `config/global/bot_satori.global.toml`。\n修改配置或填写密钥请编辑 `config/bot_satori.toml`。" /> <DocHint label="多实例" kind="tip" text="需要多个实例时，执行 `akaribot adapter instance add satori <实例 ID>`，会生成独立配置文件 `config/bot_satori-<实例 ID>.toml`。" /> <DocHint label="多实例限制" kind="limit" text="2 个已启用的实例填写相同且非空的 `satori_token` 时，守护进程会中止启动。" />

## 必填信息

- `satori_token`：服务端启用鉴权时填写，取值与服务端配置一致。未启用鉴权时可不填写。

## 连接方式

适配器仅发起出站连接，连接目标由 `satori_host` 与 `satori_port` 组成（内置默认值为 `127.0.0.1:5140`，参见 `config/global/bot_satori.global.toml`）。

连接选项与重连机制如下：

- `satori_secure` 为 `true` 时使用 TLS 连接。
- `satori_path` 用于指定服务端的路径前缀。若服务端位于反向代理的 `/satori` 路径下，请将其填写为 `satori`。
- 启动时等待服务端账号上线，最长等待 120 秒。 <DocHint label="重连策略" kind="detail" text="连接断开后递增重连。鉴权失败或重连耗尽时退出，交由守护进程重启。" />

## 平台能力

<AdapterCapabilities
  adapter="satori"
  :notes="{
    image: { label: '上传回退', kind: 'detail', text: '本机媒体文件优先上传至服务端，上传失败时回退为 Base64 数据。' },
    audio: { label: '上传回退', kind: 'detail', text: '本机媒体文件优先上传至服务端，上传失败时回退为 Base64 数据。' },
    video: { label: '上传回退', kind: 'detail', text: '本机媒体文件优先上传至服务端，上传失败时回退为 Base64 数据。' },
    reaction: { label: '仅出站', kind: 'limit', text: '表情回应仅用于展示消息的处理状态，适配器会忽略入站的表情回应事件。' },
    permission_group: { label: '角色映射', kind: 'detail', text: '权限组通过服务器角色实现，接受角色 ID 或角色名称。' },
  }"
  :hints="[
    { label: '运行开关', kind: 'detail', text: '消息节点由框架渲染为图片后发送。\n链接管理与内容审核分别由 core 配置 `config.enable_urlmanager` 与 `config.enable_dirty_check` 控制。' },
  ]"
/>

## 会话规则

- 群聊的目标前缀为 `Satori|Channel`，私聊的目标前缀为 `Satori|Private`，2 个前缀均属于 `Satori` 客户端身份。场景 ID 中包含平台名称，例如 `Satori|Channel|qq|<服务器 ID>|<频道 ID>`。
- 适配器首次发送私聊消息时请求服务端创建私聊频道，并缓存返回的频道 ID。
- 群聊消息以 `@` 机器人开头时，适配器会将其视为对机器人的命令。是否必须 `@` 机器人由 core 的 `config.mention_required` 控制。
- 适配器会忽略以 `@` 其他成员开头的群聊消息。
- 群聊消息以 `@` 机器人开头且无其他内容时，按帮助命令 <CommandInline command="help" /> 处理。
- 机器人默认忽略自身与其他机器人发送的消息。 <DocHint label="自身消息" kind="detail" text="启用 `satori_enable_listening_self_message` 后，机器人也会处理自身发送的消息。" /> <DocHint label="违规封禁" kind="detail" text="启用 `config.enable_tos` 时，被移出服务器会记录违规并封禁场景。" />

## 外部依赖

- 需要可用的 Satori 服务端及其已登录的平台账号。
- 图片上传、消息撤回与禁止发言等操作仅在服务端与接入的平台支持对应接口时可用。
