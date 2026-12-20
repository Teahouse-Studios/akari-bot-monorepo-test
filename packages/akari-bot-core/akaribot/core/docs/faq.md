---
title: 常见问题
order: 140
---

# 常见问题

本页整理日常使用、部署更新与参与贡献中的常见问题。权限模型、模块开发与 CLI 运维详情分别参见[权限](permissions.md)、[模块开发](module-development.md)与 [CLI 文档](../../../../akari-bot-cli/akaribot/cli/docs/index.md)。

## 日常使用

### 查看帮助

在会话中发送 <CommandInline command="help" /> 查看模块列表，发送 <CommandInline command="help <module>" /> 查看指定模块的命令语法与权限要求。常用选项如下：

- `--legacy`：明确输出纯文本或表格版本。
- `--img`：明确输出图片渲染版本。 <DocHint label="平台回退" kind="detail" text="目标平台不支持图片时，自动回退至纯文本。" />

### 本地预览文档

在本机预览或构建文档站点时，可执行以下命令：

```sh
akaribot docs list
akaribot docs build
akaribot docs serve
```

文档构建需要 Node.js 与 npm（版本要求以主题清单为准），构建产物位于实例目录 `cache/docs/`。 <DocHint label="面板链接" kind="detail"><CommandInline command="help" /> 面板底部的在线链接读取自 `config.toml` 的 `help_url` 与 `help_page_url`。</DocHint>

## 故障排查

### 模块无响应

模块生效需要同时满足 3 项状态，缺少任何一项都不会响应。发送命令后没有回复时，按以下内容自查：

- **是否确认模块已安装？** 运行 `akaribot module list` 查看安装列表，未安装时运行 `akaribot module add <包名>`。
- **是否确认模块已全局加载？** 运行 `akaribot module status` 查看加载状态，未加载时运行 `akaribot module load <模块名称>`。
- **是否确认模块已在当前场景启用？** 在会话中发送 <CommandInline command="module list" /> 查看启用状态，未启用时发送 <CommandInline command="module enable <模块名称>" />。

说明：

- 声明 `base=True` 的基础模块始终启用，常规模块需要由场景管理员执行 <CommandInline command="module enable" />。 <DocHint label="特权模块" kind="rule">声明 `required_superuser` 的模块仅允许超级用户启用，<CommandInline command="module enable all" /> 会跳过此类模块。</DocHint>
- 若模块已启用仍无响应，请核对平台能力与机器人权限。 <DocHint label="能力限制" kind="limit">`rss` 需要 `support_rss`，`regex`/`event` 需要 `read_all_messages`。<br />缺少权限时 <CommandInline command="module enable" /> 会提示。</DocHint> <DocHint label="静默拒绝" kind="limit" text="机器人被禁止发言或发送者处于封禁状态时，模块会静默拒绝响应。" />

### 提示权限不足

权限分为普通用户、场景管理员、超级用户与基础超级用户 <DocMetric name="core.permission_levels" /> 层（参见[权限](permissions.md)）：

- 场景管理命令被拒绝时，可由现有场景管理员执行 <CommandInline command="admin add <用户 ID>" />，或由平台原生管理员操作。
- 超级用户命令被拒绝时，可由现有超级用户执行 <CommandInline command="superuser add <用户 ID>" />。
- 仅单个 `required_superuser` 模块被拒绝时，可由超级用户执行 <CommandInline command="auth add <用户 ID> <模块>" /> 授予单模块权限。
- `base_superuser` 仅能通过 `config.toml` 维护。

## 部署问题

### 自建实例

运行环境需要满足仓库 `pyproject.toml` 声明的 Python 版本以及 [uv](https://docs.astral.sh/uv/) 包管理器要求。

初始化并启动实例的基本步骤：

```sh
uv tool install akari-bot-cli
akaribot init /opt/akaribot --adapter telegram
cd /opt/akaribot
akaribot config schema --table bot_telegram
akaribot doctor
akaribot run
```

说明：

- `akaribot init` 默认安装品牌资产、表情与常规可选依赖。 <DocHint label="精简安装" kind="tip" text="指定 `--minimal` 时仅安装最小核心依赖。" />
- 按 `config schema` 输出填写适配器登录信息，通过 `akaribot config set <字段> <值> --table <表名>` 写入的值会自动按模板类型转换。
- 模块通过 `akaribot module add <包名>` 安装。历史部署迁移参见[命令参考中的 migrate](../../../../akari-bot-cli/akaribot/cli/docs/commands.md#migrate)。

## 版本更新

在宿主机通过 CLI 统一更新核心、模块与适配器：

```sh
akaribot module update --all
```

说明：

- 在会话中执行 <CommandInline command="update" /> 会调用 `akaribot module update --defer-runtime`。 <DocHint label="延迟生效" kind="detail">该模式仅下载安装包并同步配置，代码生效与数据库迁移延后至执行 <CommandInline command="restart" /> 时完成。</DocHint>
- 在宿主机直接更新时，若涉及底层数据结构变更，请先停止实例并备份数据库与配置目录。CLI 本身按 `uv tool` 标准方式更新。

## 参与贡献

### 提交反馈

提交 Issue 前请先检索同类记录。缺陷报告请附带简要描述、复现步骤、预期结果、实际表现与日志。功能建议请说明应用场景与思路，模板参见 [CONTRIBUTING.md](https://github.com/Teahouse-Studios/akari-bot/blob/master/CONTRIBUTING.md)。

<NoticeBox type="warning" title="安全问题不要公开">

涉及安全漏洞与敏感信息的缺陷不得提交至公开 Issue 或公开讨论区，请通过 `SECURITY.md` 中列出的私密沟通渠道联系维护团队。

</NoticeBox>

### 贡献代码

- 代码贡献请 Fork 仓库并创建英文分支（新功能 `dev/`，修复 `fix/`），提交前需要通过 Ruff、注释检查、边界检查与版本一致性检查，具体命令参见[开发流程](development-workflow.md)。
- 多语言翻译通过 Weblate 提交，简体中文以外的翻译讨论请勿提交至 GitHub Issue。

## 开源许可

不同组件采用各自对应的许可协议，具体条款以各成员包 `pyproject.toml` 与 `LICENSE` 文件为准。各部分许可协议如下：

- `core`、官方内置模块与平台适配器：AGPL-3.0-only
- 字体资产：OFL-1.1
- 品牌视觉资产：专有商业授权
- `akari-bot-html2text`：GPL-3.0

分发衍生版本时必须遵守对应协议。AGPL-3.0 要求向网络服务终端用户公开完整源代码。

## 相关文档

- 核心文档总入口，参见[核心运行时](index.md)。
- 开发环境与提交流程，参见[开发流程](development-workflow.md)。
- 权限分层与授权命令，参见[权限](permissions.md)。
