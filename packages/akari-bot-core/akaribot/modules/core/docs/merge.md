---
order: 41
---

# merge

此模块用于将已退役客户端的用户与场景数据迁移至目标客户端。它属于隐藏模块，仅在 `retired_clients` 非空时加载。

迁移命令注册在 `bind` 模块上，此模块本身仅保留退役公告的正则触发规则。

## 数据迁移

私聊中执行迁移会一并处理发送者与私聊场景的数据，群聊中执行则迁移当前场景的数据。

### `bind merge`

<CommandUsage usage="bind merge" permission="public" :aliases="['merge']" />

在已退役的源客户端上生成迁移码。<DocHint kind="limit" label="注册范围" text="仅在已退役的源客户端上注册。" /><DocHint kind="rule" label="执行权限" text="私聊中执行时一并迁移发送者与私聊场景数据，群聊中执行要求具备场景管理员权限。" />

### `bind merge-token`

<CommandUsage usage="bind merge-token <code>" :params="['code=另一处生成的迁移码']" permission="public" :aliases="['merge token']" />

在目标客户端使用迁移码合并用户与场景数据。<DocHint kind="detail" label="迁移范围" text="迁移码与绑定码分开存储，互不影响。\n操作会改写模块数据表中以平台 ID 为主键的数据，并同步管理员、封禁列表与消息通道。" /><DocHint kind="detail" label="配置格式" text="`retired_clients` 格式为 `<源客户端> -> <目标客户端>`，仅填写源客户端时仅保留退役公告，同时填写两者时才注册迁移命令。" />
