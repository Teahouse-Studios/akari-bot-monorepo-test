---
title: 安装与开发
---

# phigros：安装与开发

<!-- @include: @/_snippets/developer-notice.md -->

## 安装

请运行以下命令安装此模块：

```bash
akaribot module add akari-bot-module-phigros
```

安装后，管理员需要在会话中执行 <CommandInline command="module enable phigros" /> 启用模块。

## 配置项

<ModuleConfig />

## 权限

<CommandInline command="phigros update" /> 要求超级用户权限，其余命令对所有用户开放。

## 平台能力

各命令的会话与平台能力要求如下：

- <CommandInline command="phigros login" />：仅限私聊使用。<DocHint label="平台回退" kind="rule" text="目标平台支持发送图片时发送二维码与授权链接，否则仅提供授权链接。" />
- <CommandInline command="phigros bind" />：在公开群聊中执行时，机器人会先发送警告并撤回命令消息。<DocHint label="适用平台" kind="detail" text="包含 Discord 频道、KOOK 群组、Matrix 房间、QQ 群聊、QQBot 群聊与频道、Telegram 群组与超级群组。" />

执行 <CommandInline command="phigros b30" /> 时会生成图片结果，执行 <CommandInline command="phigros score" />、<CommandInline command="phigros song" /> 与 <CommandInline command="phigros random" /> 时，若本机存在对应曲目封面则会附带发送。<DocHint label="字体依赖" kind="detail" text="图片渲染依赖 `akari-bot-assets-fonts` 提供的字体资源。" />

## 数据表

<ModuleData />

绑定信息数据表 `module_phigros_bind_info` 包含以下字段：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `union_id` | 字符串，主键 | 用户 Union ID |
| `session_token` | 字符串 | 云存档会话令牌 |
| `username` | 字符串 | 玩家昵称 |
| `is_international` | 布尔 | 是否为国际服账号，默认为 `false` |

包内 `migrations/` 目录提供 `module_phigros_bind_info` 数据表的结构迁移脚本。

曲目资源存放在模块的包数据目录中，包含以下文件与目录：

- `song_info.json`：曲目信息文件。
- `illustration/`：曲目封面目录。
- `resource_version.txt`：已下载的资源版本号。

定时任务每小时自动检查资源版本，更新失败时仅记录警告日志，等待下一周期重试。

## 运行依赖

<PackageDependencies package="akari-bot-module-phigros" />

## 外部服务

外部服务接口如下：

- **云存档**：国服 `https://rak3ffdi.cloud.tds1.tapapis.cn`，国际服 `https://kviehlel.cloud.ap-sg.tapapis.com`。
- **TapTap 登录**：`https://accounts.tapapis.cn` 与 `https://open.tapapis.cn`。
- **曲目资源**：`https://raw.githubusercontent.com/7aGiven/Phigros_Resource` 的 `info` 分支与 `illustrationLowRes` 分支。
