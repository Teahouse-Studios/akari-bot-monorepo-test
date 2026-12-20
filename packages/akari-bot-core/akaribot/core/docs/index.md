---
title: 核心运行时
order: 0
---

# 核心运行时

本页汇总 AkariBot 核心运行时的阅读路径、文档地图与包级定位，帮助你按目标找到对应文档。

`akaribot.core` 是 AkariBot 的核心运行时框架，由 `akari-bot-core` 包提供。

该包负责守护进程、消息解析、会话模型、配置、数据库、计划任务与跨进程通信，并内置 `akaribot.modules.core` 基础模块（参见[内置模块](../../modules/core/docs/index.md)）。

## 阅读指引

核心专题文档按“基础”与“进阶”2 个标签页组织。先阅读“基础”页完成入门与常用操作，需要深入内部机制或维护细节时再切换至“进阶”页。

首次阅读核心文档时，请按当前目标选择对应的阅读顺序。

### 开发功能模块

1. 先按[模块开发](module-development.md)的“基础”页完成最小模块 `greet` 的生成、安装与运行，再按需阅读[进阶页](module-development-advanced.md)。
2. 查阅[消息 API](message-api.md)，了解回复消息与多轮等待交互，消息链与元素回退参见[进阶页](message-api-advanced.md)。
3. 按需查阅[权限](permissions.md)、[配置](config.md)、[数据库](database.md)与[本地化](i18n.md)的“基础”页，为模块补充对应功能。

### 接入新聊天平台

1. 先阅读[适配器开发](adapter-development.md)，了解适配器包结构、能力声明与 `ContextManager` 实现。
2. 结合[架构](architecture.md)，理解平台进程、Server 进程与消息收发流程。
3. 需要自定义跨进程接口或控制信号时，查阅 [JobQueue](queue.md) 与[公开 API](public-api.md)。

### 参与仓库开发

先阅读[开发流程](development-workflow.md)，完成环境搭建并了解测试与提交前检查命令。

### 排查故障

1. 遇到启动、权限或模块无响应问题时，优先查阅[常见问题](faq.md)。
2. 排查多进程、存储或渲染问题时，再深入阅读[架构](architecture.md)、[配置](config.md)、[数据库](database.md)、[JobQueue](queue.md) 与 [WebRender](webrender.md)。

## 文档地图

核心文档按“开发入门 → 常用开发能力 → 底层机制 → 接口参考与常见问题”分为 5 组，其中 13 个核心专题分为“基础”与“进阶”2 个标签页。

### 开发入门

| 页面 | 适合谁读 | 内容概要 |
| --- | --- | --- |
| [模块开发](module-development.md) | 模块开发者 | 基础页介绍 `greet` 创建、命令语法与基础多轮对话，[进阶页](module-development-advanced.md)涵盖正则、定时推送、Hook、事件与模块清单 |
| [适配器开发](adapter-development.md) | 适配器开发者 | 基础页介绍包结构、平台能力与 `ContextManager`，[进阶页](adapter-development-advanced.md)涵盖多实例、配置模板与本地化 |
| [开发流程](development-workflow.md) | 仓库贡献者 | 基础页介绍环境准备、常用测试与代码风格，[进阶页](development-workflow-advanced.md)涵盖并发测试、质量检查与提交规范 |

### 常用开发能力

| 页面 | 适合谁读 | 内容概要 |
| --- | --- | --- |
| [消息 API](message-api.md) | 模块开发者 | 基础页介绍会话对象、发送与等待交互，[进阶页](message-api-advanced.md)涵盖消息链、元素构造器与自动回退 |
| [权限](permissions.md) | 模块开发者、管理员 | 基础页介绍权限分层与代码声明，[进阶页](permissions-advanced.md)涵盖运行时管理命令与单模块授权 |
| [配置](config.md) | 模块与适配器开发者 | 基础页介绍配置原则、模板声明与字段注释，[进阶页](config-advanced.md)涵盖文件布局、全局默认层与只读迁移 |
| [数据库](database.md) | 模块开发者 | 基础页介绍核心设计与 `DBModel` 定义，[进阶页](database-advanced.md)涵盖 Union 实体、并发写入、双连接与迁移 |
| [本地化](i18n.md) | 模块与适配器开发者 | 基础页介绍 `I18NContext` 与语言文件维护，[进阶页](i18n-advanced.md)涵盖模板插值、会话语言与运行时快照 |
| [占位符](placeholders.md) | 模块开发者 | 基础页介绍 KE 码、I18N 标记与 AT 码常用写法，[进阶页](placeholders-advanced.md)涵盖详细参数、解析顺序与转义 |

### 底层机制

| 页面 | 适合谁读 | 内容概要 |
| --- | --- | --- |
| [架构](architecture.md) | 适配器开发者、维护者 | 基础页介绍核心角色、代码结构与消息流程，[进阶页](architecture-advanced.md)涵盖进程模型与生命周期 |
| [JobQueue](queue.md) | 适配器开发者、维护者 | 基础页介绍 RPC、广播信号与后端选型，[进阶页](queue-advanced.md)涵盖队列配置与底层节点机制 |
| [WebRender](webrender.md) | 部署者、模块开发者 | 基础页介绍运行模式、启用与模块调用，[进阶页](webrender-advanced.md)涵盖配置项、回退规则与运维命令 |

### 接口参考

| 页面 | 适合谁读 | 内容概要 |
| --- | --- | --- |
| [公开 API](public-api.md) | 模块与适配器开发者 | 基础页速查模块常用公开接口，[进阶页](public-api-advanced.md)涵盖底层接口与适配器专用接口 |
| [完整 API 导出清单](api-reference.md) | 所有开发者 | 由源码自动生成的完整导出签名与参数索引 |

### 常见问题

| 页面 | 适合谁读 | 内容概要 |
| --- | --- | --- |
| [常见问题](faq.md) | 部署者、开发者 | 模块无响应、权限不足、自建实例、实例更新与贡献指南 |

## 核心定位

功能模块与平台适配器均通过稳定公开接口接入核心运行时。

模块导入 `akaribot.core.api`，适配器额外导入 `akaribot.core.api.adapters`，内置模块同样遵循该分层约束。

关键约定如下：

- `akaribot`、`akaribot.modules`、`akaribot.adapters` 为无 `__init__.py` 的 [PEP 420](https://peps.python.org/pep-0420/) 命名空间目录，`akaribot.core` 为常规包。
- `CORE_API_VERSION` 定义公开 API 版本号，运行时通过 `__api_version__` 导出。 <DocHint label="兼容声明" kind="rule" text="各成员包在 `manifest.toml` 的 `requires_core_api` 中声明兼容区间，注册前由框架校验。" />
- 实例根目录由环境变量 `AKARI_INSTANCE_DIR` 指定，未设置时使用进程当前目录。 <DocHint label="配置覆盖" kind="detail" text="配置目录可通过环境变量 `AKARI_CONFIG_PATH` 单独覆盖。" />

## 包依赖

核心运行时依赖：<PackageDependencies package="akari-bot-core" />。

可选依赖组（extra）如下：

| extra | 内容 |
| --- | --- |
| `s3` | `akari-bot-s3`，S3 兼容对象存储 |
| `smtp` | `akari-bot-smtp`，SMTP 邮件上报 <DocHint label="未安装时" kind="limit" text="未安装该依赖组时，系统强制停用邮件上报功能。" /> |
| `mysql` | `asyncmy` 驱动 |
| `image`、`chart` | `matplotlib`，统计图表 |
| `full` | 上述 4 项以及品牌与表情资源包 |

多进程职责与运行细节参见[架构](architecture.md)。
