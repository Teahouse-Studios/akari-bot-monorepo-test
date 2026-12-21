---
order: 63
---

# webrender

查看与控制网页渲染服务，命令仅限超级用户执行。

## 渲染服务管理

### `webrender status`

<CommandUsage usage="webrender status" permission="superuser" />

输出网页渲染服务的当前状态。

### `webrender start`

<CommandUsage usage="webrender start" permission="superuser" />

启动本机渲染服务。启动成功后重新检查渲染状态，并将结果写入运行时记录。

### `webrender stop`

<CommandUsage usage="webrender stop" permission="superuser" />

停止渲染服务，随后重新检查渲染状态，并将结果写入运行时记录。

<ChatExample
  :messages="[
    { role: 'user', text: '~webrender stop' },
    { role: 'bot', key: 'message.success' },
  ]"
/>

### `webrender reload`

<CommandUsage usage="webrender reload" permission="superuser" />

先停止再重新初始化渲染服务，重启本机浏览器实例。

主要配置项分类如下（完整字段说明参见[网页渲染配置](../../../core/docs/webrender.md)）： <DocHint label="文件位置" kind="detail" text="默认值保存在 `config/global/webrender.global.toml`。\n修改配置请编辑 `config/webrender.toml`。" />

- 本机浏览器配置项中，`enable` 控制开关，`browser_type` 与 `browser_executable_path` 指定浏览器类型与路径，`headless` 控制无界面模式（headless）。
- 远程服务配置项中，`remote_only` 与 `remote_web_render_url` 用于连接外部 WebRender 实例。

渲染服务不可用时，依赖截图的命令会自行处理失败结果。<DocHint kind="detail" label="失败回退" text="部分命令会回退为纯文本输出，其余命令直接终止并跳过图片发送。" />
