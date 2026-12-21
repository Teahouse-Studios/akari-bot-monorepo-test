# Matrix 适配器

Matrix 适配器使用机器人账号登录 Matrix 主服务器（Homeserver），通过客户端同步协议收发房间消息。

## 平台概述

适配器使用访问令牌恢复登录，并持续同步房间事件。收到房间邀请时，适配器会自动加入房间。入站的房间消息与表情回应会转换为会话，成员变动会转换为核心事件。 <DocHint label="忽略事件" kind="detail" text="适配器会忽略消息编辑事件和 `m.notice` 消息。" />

## 安装

在实例目录中执行：

```sh
akaribot module add akari-bot-adapter-matrix
```

将 `bot_matrix.enable` 设为 `true` 后，守护进程会在启动时加载并运行它。

## 配置

完整配置字段与默认值参见[配置项](config.md)。 <DocHint label="文件位置" kind="detail" text="默认值保存在 `config/global/bot_matrix.global.toml`。\n修改配置或填写密钥请编辑 `config/bot_matrix.toml`。" /> <DocHint label="多实例" kind="tip" text="需要多个实例时，执行 `akaribot adapter instance add matrix <实例 ID>`，会生成独立配置文件 `config/bot_matrix-<实例 ID>.toml`。" />

## 必填信息

- `matrix_homeserver`：机器人账号所属主服务器地址，末尾不得包含斜杠。
- `matrix_user`：形如 `@name:server` 的完整用户 ID。
- `matrix_token`：机器人账号的访问令牌。
- `matrix_device_id`：与 `matrix_token` 属于同一登录会话的设备 ID，两者必须来自同一设备。

可选字段 `matrix_device_name` 用于自定义显示名称，启动时适配器会将其写入当前设备信息。

## 平台能力

<AdapterCapabilities
  adapter="matrix"
  :notes="{
    image: { label: 'm.image', kind: 'detail', text: '媒体附件按 `m.image` 转换。' },
    audio: { label: 'm.audio', kind: 'detail', text: '媒体附件按 `m.audio` 转换。' },
    video: { label: 'm.video', kind: 'detail', text: '媒体附件按 `m.video` 转换。' },
    reaction: { label: '触发命令', kind: 'detail', text: '`m.reaction` 事件可触发命令处理。' },
    quote: { label: '富回复', kind: 'detail', text: '引用回复支持富回复与线程根消息。' },
    delete: { label: 'redact', kind: 'detail', text: '撤回消息通过 Matrix 的 `redact` 接口实现。' },
  }"
/>

## 会话规则

- 所有入站消息的目标前缀均为 `Matrix|Room`，按房间场景处理。
- 私聊使用仅包含双方的房间。发送私聊消息时，适配器先查找与该用户的私聊房间，未找到时自动创建。
- 房间消息以机器人完整用户 ID 开头时，适配器会将其视为 `@` 机器人。是否必须 `@` 机器人由 core 的 `config.mention_required` 控制。

## 外部依赖

- Matrix 主服务器。
- 端到端加密（可选）。 <DocHint label="加密启用" kind="detail" text="运行环境安装 `olm` 后才会启用端到端加密。" /> <DocHint label="密钥备份" kind="detail" text="设置备份口令后，关闭时将 Megolm 密钥导出至 `data/private/matrix/matrix_store/`。" />
<!-- @include: @/_snippets/adapter-proxy.md -->
