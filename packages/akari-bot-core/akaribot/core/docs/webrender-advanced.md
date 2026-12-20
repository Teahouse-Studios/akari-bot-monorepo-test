---
title: WebRender（进阶）
order: 81
tab_group: webrender
tab_label: 进阶
---

# WebRender（进阶）

本文说明 WebRender 的配置字段、回退机制、运维命令与进程生命周期。运行模式选型与模块调用示例参见 [WebRender（基础）](webrender.md)。

## 配置项

<ModuleConfig table="webrender" />

<ModuleConfigFields table="webrender" />

## 文本回退

`await check_web_render_status()` 返回 `False` 时，调用方无需发起截图请求。

帮助菜单在渲染前检查 `Bot.Info.web_render_status`，服务不可用时自动展示为文字或表格。未预先检查的模块在调用失败返回 `None` 后同样转为纯文本输出。

## 远程回退

<NoticeBox type="info" title="远程回退">

配置 `remote_web_render_url` 后，本机渲染失败时自动改用远程服务：

- 本机浏览器未初始化、渲染结果为空或发生异常时，均判定为本机渲染失败。
- 远程服务也执行失败时，客户端返回空结果。
- 设置 `remote_only=true` 时跳过本机浏览器，此时远程地址必须有效且可访问。

</NoticeBox>

## 运维命令

内置基础模块 `webrender` 提供以下超级用户管理命令：

| 命令 | 说明 |
| --- | --- |
| <CommandInline command="webrender status" /> | 查看渲染服务状态 |
| <CommandInline command="webrender start" /> | 按当前配置初始化 <DocHint label="远程模式" kind="detail" text="`remote_only` 模式下仅检查远程服务状态。" /> |
| <CommandInline command="webrender stop" /> | 关闭本机浏览器 <DocHint label="远程模式" kind="detail" text="`remote_only` 模式下仅更新状态标志。" /> |
| <CommandInline command="webrender reload" /> | 先关闭再重新初始化 |

## 进程生命周期

Server 启动时在后台任务中调用 `init_web_render()`，并将 `check_web_render_status()` 的结果写入 `Bot.Info.web_render_status`。

初始化失败时，系统仅记录日志并将服务状态标记为不可用。进程退出时由 `close_web_render()` 关闭本机浏览器。

## 相关文档

- <CommandInline command="webrender" /> 命令的权限与示例，参见[内置工具](../../modules/core/docs/webrender.md)。
- `web_render` 与图像辅助接口的完整导出，参见[公开 API](public-api.md)。
- 配置分层与修改方式，参见[配置](config.md)。
