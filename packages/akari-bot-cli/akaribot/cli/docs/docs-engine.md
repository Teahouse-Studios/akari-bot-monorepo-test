# 文档引擎

本文介绍 AkariBot 文档引擎（实现于 `akaribot/cli/docs_engine/`），面向文档作者、主题维护者与部署运维人员。

文档引擎负责将实例中所有已安装包的 `docs/` 汇总为一个 VitePress 站点，支持构建缓存、静态预览、热更新开发预览与远程部署。

## 快速开始

在本机编写与预览文档通常仅需 3 步：

1. 执行 `akaribot docs list`，确认目标包的文档已被收录且无目录警告。
2. 执行 `akaribot docs dev`，启动热更新开发服务器实时预览改动。
3. 执行 `akaribot docs build` 与 `akaribot docs serve`，生成并核对最终静态产物。

## 前置条件

### 工具链要求

- 环境中需要可用的 Node.js 与 `npm`，版本要求由当前主题的清单文件声明。 <DocHint label="安装方式" kind="detail" text="内置主题执行 `npm ci`，外部主题执行 `npm install`。" />
- 首次构建需要联网安装依赖。 <DocHint label="离线要求" kind="limit" text="离线模式要求 `cache/docs/node_modules` 已就绪。" />

## 命令速查

<CliCommandList group="docs" />

说明：

- `list` 优先通过 core 入口读取包清单，CLI 自身文档始终参与汇总。 <DocHint label="回退" kind="detail" text="core 入口不可用时，命令回退至注册表并输出警告。" />
- `build`、`serve` 与 `deploy` 会实时输出阶段进度与子进程日志。 <DocHint label="输出流" kind="rule" text="指定 `--json` 时标准输出仅包含结果或事件，日志写入标准错误。" />

### 目录发现

各成员包通过 `docs/config/global/docs.global.toml`（或 `.json`）声明标题、简介、分类与品牌插槽，并可用 `docs/config/docs.toml`（或 `.json`）覆盖同名键。 <DocHint label="兼容" kind="detail" text="缺少 `docs/config/` 目录时回退至旧版 `docs/doc.toml`。" />

### 侧边栏结构

- **首页与分组图标**：侧边栏首位固定为“首页”。一级分组图标在 `[icons]` 中配置，分类图标在 `[category_icons]` 中配置。 <DocHint label="取值" kind="detail" text="图标取值为主题注册的 Material 3 Expressive（M3E）图标名称。" />
- **模块分组**：模块文档按 `category` 在侧边栏分组，条目显示模块名称。
- **模块页内标签**：同一模块目录中的页面共享单个侧边栏条目并展示为页内标签。其中 `index.md` 对应“使用方法”，`development.md` 对应“安装与开发”，其余页面按 `order` 居中排列。 <DocHint label="主题差异" kind="detail" text="内置 `bundled` 主题省略标签栏，开发页作为常规页面列出。" />
- **包级概览与子分组**：声明 `overview = false` 的包省略包级概览页，入口直达首页并直接列出页面。 <DocHint label="子分组" kind="detail" text="front matter 包含相同 `submenu` 的页面归入同一子分组。" />
- **同级标签组**：同一包内 `tab_group` 相同且至少包含 2 个页面的同级文档合并为页内标签组（例如“基础”与“进阶”），标签文字由 `tab_label` 指定（省略时使用 `title`）。 <DocHint label="主题表现" kind="detail" text="外部 M3E 主题在侧边栏展示单个条目并渲染页首标签栏。\n内置 `bundled` 主题在侧边栏嵌套列出并在页首渲染回退标签栏。" />

## 站点配置

默认配置由包内 `akaribot/cli/docs_engine/defaults.toml` 提供。

实例根目录下的 `docs.toml` 为用户覆盖层，文档引擎仅以只读方式读取该文件，未配置的键使用默认值。文件格式无效或配置表类型错误时，命令输出配置异常提示并退出。

### `docs.toml` 示例

以下示例展示常用的站点配置结构：

```toml
[site]
title = "小可（AkariBot） · 文档"
lang = "zh-CN"
base = "/"
logo = ""
logo_dark = ""
avatar = ""  # 对话示例的机器人头像
character = ""
credits = ""
favicon = ""
command_prefix = ""  # 为空时使用实例核心配置的首个命令前缀
pyodide_url = ""     # 像素动画预览使用的 Pyodide 镜像基础地址，为空时使用内置镜像列表
locales = ["zh-CN"]  # 首项为默认语言，仅列一项时等同于单语言站点

[locales.zh-CN]
label = "简体中文"

[labels]
home = "首页"
overview = "概览"
usage = "使用方法"
development = "安装与开发"

[group_titles]
core = "核心"
module = "模块"

[footer]
title = "关于小可"
text = [
    "小可是由 Teahouse Studios 出品的多功能、跨平台、可自由扩展的聊天机器人助手，基于 AGPL-3.0 协议开源。",
    "请支持开发团队的工作，以便持续开发与维护。",
]

[[footer.links]]
text = "爱发电"
link = "https://afdian.com/a/teahouse"
icon = "afdian"

[[footer.links]]
text = "GitHub"
link = "https://github.com/Teahouse-Studios/akari-bot"
icon = "github"

[icons]
home = "home"
module = "widgets"

[category_icons]
"音游查询" = "music_note"

[assets]
favicon = "favicon.ico"

[build]
out_dir = "cache/docs/site"
webp = true
webp_keep_original = true

[theme]
source = "auto"
color = "#d69cdd"

[deploy]
# 由命令层解释，引擎原样传递
```

### 核心配置项说明

| 配置节 | 关键字段 | 说明 |
| --- | --- | --- |
| `[site]` | `title`、`lang`、`base` | 站点标题、语言标签与部署基础路径。 <DocHint label="环境变量" kind="detail" text="环境变量 `AKARIBOT_DOCS_BASE` 的优先级高于 `site.base`，引擎会自动将基础路径规范化为 `/.../` 形式。" /> |
| `[site]` | `command_prefix` | 命令前缀，同时用于 `CommandUsage` 与构建阶段展开的 `CommandInline`。 <DocHint label="回退顺序" kind="detail" text="为空时读取核心配置 `[config].command_prefix` 首项，无可用前缀时 `CommandInline` 回退至默认前缀 `~`。" /> |
| `[site]` | `pyodide_url` | 像素动画预览使用的 Pyodide 镜像基础地址，为空时使用内置公共镜像列表。 <DocHint label="环境变量" kind="detail" text="环境变量 `AKARIBOT_DOCS_PYODIDE_URL` 的优先级高于配置文件。" /> |
| `[site]` / `[locales.<标签>]` | `locales`、`label` | 多语言清单，首项必须与 `site.lang` 一致。 <DocHint label="缺失页" kind="detail" text="非默认语言读取 `docs/<标签>/`，缺失页面自动复制默认语言版本。" /> |
| `[site]`（品牌插槽） | `logo`、`logo_dark`、`avatar`、`character`、`credits` | 写入 `themeConfig.akari.brand`。 <DocHint label="来源路径" kind="detail" text="依次读取 `docs.toml`、首个 `brand = true` 包与内置资源，路径不得超出实例目录。" /> |
| `[footer]` | `title`、`text`、`image`、`links` | 页脚内容，`image` 默认使用角色立绘。 <DocHint label="图标开关" kind="detail" text="`afdian`、`github` 使用内置图标。`enabled = false` 仅保留落款。" /> |
| `[build]` | `out_dir`、`webp`、`webp_keep_original` | `out_dir` 默认为 `cache/docs/site`。`webp` 与 `webp_keep_original` 默认启用，生成 WebP 并保留原图。 |
| `[theme]` | `source`、`color` | `source` 可设为 `auto`、`bundled`、`file:<路径>` 或相对路径。`color` 为 `#rrggbb` 格式，写入主题默认主色。 <DocHint label="查找顺序" kind="detail" text="`auto` 依次查找实例根目录与模板子模块，环境变量 `AKARIBOT_DOCS_THEME` 优先。" /> |
| `[labels]` / `[group_titles]` | — | 控制侧边栏与分组标题文案。 |
| `[icons]` / `[category_icons]` | — | 控制一级分组与分类图标。 |
| `[assets]` | `favicon` | 控制内置 `favicon`。 |

## 站点部署

每次部署都会向 `.docs/state.json` 追加记录。 <DocHint label="CI 构建" kind="detail" text="GitHub Pages 工作流通过 `AKARIBOT_DOCS_BASE` 注入路径前缀。" />

### Vercel 部署

以下示例展示 Vercel 部署配置：

```toml
[deploy]
provider = "vercel"

[deploy.vercel]
project_id = "prj_xxx"   # 与 org_id 同时指定时直接部署
org_id = "team_xxx"
project = "akaribot-docs" # 仅指定项目名称时先运行 vercel link
scope = "team-slug"
```

密钥仅从环境变量 `VERCEL_TOKEN` 读取，保持配置文件与状态文件无敏感信息。

### S3 部署

以下示例展示 S3 兼容存储部署配置：

```toml
[deploy]
provider = "s3"

[deploy.s3]
endpoint = "https://<account>.r2.cloudflarestorage.com"
bucket = "akaribot-docs"
region = "auto"
prefix = "docs/"
public_url = "https://docs.example.com"
addressing = "auto"       # auto / path / virtual
cache_control = ""        # 为空时 HTML 使用 no-cache，assets/ 使用 immutable
```

S3 密钥仅从环境变量 `AWS_ACCESS_KEY_ID`、`AWS_SECRET_ACCESS_KEY` 与可选 `AWS_SESSION_TOKEN` 读取。 <DocHint label="字段校验" kind="rule" text="`[deploy.s3]` 缺少 `bucket`、`endpoint` 或 `region` 字段时会在上传前退出。" />

## 进阶机制

### 生成产物

| 路径 | 内容 |
| --- | --- |
| `cache/docs/src` | 生成的 VitePress 源目录（每次构建前清空） |
| `cache/docs` | Node 工具链与 `node_modules` |
| `cache/docs/site` | 默认静态输出目录（可由 `build.out_dir` 覆盖） |
| `cache/docs/dev` | 开发模式源目录（保留 `node_modules` 与缓存） |
| `.docs/state.json` | 构建校验信息与部署记录 |

### 安全边界

生成器仅允许向 `cache/docs` 写入文件，并校验源文件路径位于各成员包的 `docs/` 目录中。

### 构建缓存

内容与配置未变化时自动复用现有构建产物，指定 `--force` 时强制重建。 <DocHint label="排查" kind="tip" text="更新主题后未生效时运行 `akaribot docs status` 核对实际主题目录。" />

### 静态预览

站点启用 `cleanUrls`，`serve` 默认绑定本机回环地址。 <DocHint label="路径映射" kind="detail" text="`a.md` 映射为 `/a`，`index.md` 映射为 `/<包 key>/`。" /> <DocHint label="响应标头" kind="detail" text="响应附带 `Cache-Control: no-store`，未命中时返回 `404.html`。" />

### 热更新开发模式（`dev`）

`dev` 监听各成员包 `docs/`、`snippets/`、主题目录与 `docs.toml`，增量同步至 `cache/docs/dev`：

- **防抖同步**：文件变动会自动防抖合并。 <DocHint label="监听选项" kind="detail" text="`--interval` 调整间隔，`--package` 限定监听范围。" />
- **端口与互斥**：默认端口 `5173`，运行期间与 `clean`、`install-deps`、`serve` 互斥。 <DocHint label="端口分配" kind="detail" text="端口占用或传入 `--port 0` 时自动分配。" />
- **输出模式**：输出独立于正式构建，指定 `--json` 时逐行输出事件。

### 主题清单

外部主题通过根目录 `docs-theme.json` 声明目录、Node.js 与 VitePress 版本要求及依赖。

- **页脚插槽**：主题提供 `composables/useAkariConfig.ts` 时，生成器自动接入统一页脚组件，原模板目录保持不变。
- **主题更新**：仓库通过 `vendor/akari-bot-docs-template` 子模块管理外部主题，日常运行 `akaribot docs sync-theme` 更新，依赖变化后运行 `akaribot docs install-deps`。

### 可用组件

文档引擎与主题按职责提供以下组件，供包内 Markdown 页面调用：

| 分类 | 组件 | 用途 |
| --- | --- | --- |
| 元数据与目录 | `ModuleMeta`、`ModuleAlias`、`ModuleConfig`、`ModuleData`、`ModuleConfigFields`、`AdapterCapabilities`、`PackageDependencies`、`ApiCatalog`、`SupportedLanguages` | 展示模块与适配器元数据、配置表、依赖与接口目录。 <DocHint label="自动补齐与依赖过滤" kind="detail" text="`ModuleData` 与 `ModuleAlias` 省略 `tables` 或 `names` 时在构建阶段自动补齐。\n`PackageDependencies` 按包元数据 `Requires-Dist` 过滤可选依赖组（`extra`）后渲染。" /> |
| 命令与交互示例 | `CliCommandOptions`、`CommandUsage`、`ChatExample` | 展示 CLI 选项、机器人命令用法与对话示例。 |
| 提示与视觉预览 | `DocHint`、`NoticeBox`、`PixelPreview` | 展示行内角标、提示框与像素动画预览。 <DocHint label="主题实现" kind="detail" text="外部模板的 `PixelPreview` 基于 `@m3e/web` 实现，内置 `bundled` 主题提供原始样式回退。" /> |
| 引擎内置生成 | `DocMetric`、`PackageCatalog`、`CliCommandList`、`FactList` | 由文档引擎为 2 套主题统一注册，自动渲染动态计数、包目录、CLI 命令清单与源码静态枚举。 |

除上述组件外，构建阶段还提供 2 项页面语法扩展：

- **行内命令（`CommandInline`）**：正文行内会话命令使用 `<CommandInline command="module enable <模块名称>" />`（支持通过 `prefix` 属性覆盖前缀）。构建阶段按 `site.command_prefix` 或核心配置 `[config].command_prefix` 首项展开为行内代码，无可用前缀时回退至 `~`。
- **公共片段复用**：`akaribot/cli/docs_engine/snippets/` 下的公共 Markdown 片段在生成阶段复制至 `_snippets/`，页面通过 `<!-- @include: @/_snippets/<文件名>.md -->` 复用。

#### `DocHint` 渐进展开角标

用于将次要细节、限制与规则收纳至行内角标。 <DocHint label="编写规则" kind="rule" text="插槽内的占位符必须用反引号包裹，避免 VitePress 解析为未闭合标签。\nMarkdown 表格单元格内仅使用自闭合形式且避免未转义竖线。" />

- **交互方式**：桌面端悬停或单击展开（点击外部或按 `Esc` 键关闭），移动端（`<= 640px`）弹出底部抽屉（点击遮罩或下滑关闭）。
- **常用属性**：`label`、`title`、`kind` 与 `position`。 <DocHint label="属性取值" kind="detail" text="`kind` 支持 `detail`、`tip`、`rule`、`limit`，默认标签分别为“细节”“提示”“规则”“限制”。\n`position` 支持 `above`、`below`、`above-after`、`below-after`。" />
- **内容格式**：`text` 支持行内反引号代码、Markdown 链接与 `\n` 换行，避免使用原始 HTML 标签。需要嵌入链接或 `CommandInline` 时，请改用默认插槽。
- **主题实现**：外部 M3E 主题基于 `m3e-rich-tooltip` 渲染，内置 `bundled` 主题使用 VitePress CSS 变量与 `<Teleport to="body">` 渲染浮层，无 `@m3e/web` 依赖。

#### `ChatExample` 构建阶段扩展

- **多语言文案展开**：`:messages` 与 `:buttons` 支持传入 `key`、`params`、`parts`、`lines` 与 `scope`。构建阶段按目标语言读取对应包的 `locales/<语言>.json` 与核心术语表生成文本，动态结果继续使用 `:log` 或纯 `{ role, text }`。
- **消息角标**：`:messages` 与 `:buttons[].messages` 中的 `user`、`bot`、`divider` 消息均支持 `hint` 或 `hints` 字段，在气泡旁渲染 `DocHint` 角标并同步展开其中的 i18n 键。 <DocHint label="字段格式" kind="detail" text="`hint` 可为字符串或 `{ label?, title?, text, kind? }` 对象，`hints` 为同结构数组。" />
- **气泡与媒体增强（外部模板）**：支持 `markdown: true`、图片预览浮层、`{natural}` 原始尺寸与 `image-width`，并支持尾部图片合并气泡、波浪号或居中文字分隔线（`〰〰〰` / `--- 文字 ---`）。
- **卡片与按钮交互（外部模板）**：支持 `:card` 机器人卡片、嵌套按钮、`dismiss: true` 与 `:one-shot="true"`。

### 文档编写约定

- **语言与命名**：包内文档使用简体中文，页面以一级标题开头，文件名采用小写英文与连字符。
- **图片与资源**：图片放在 `docs/` 下随页面发布至 `/<包 key>/`，组件按相对路径引用。
- **站内与跨包链接**：站内链接遵循 `cleanUrls` 形式。跨包链接以目标包 `docs/` 下的相对路径书写，生成器会自动转换为站点 URL，站内绝对路径保持不变。
- **内容时态**：页面正文仅描述当前行为，变更历史交由 git 记录。

## 相关文档

- [命令参考](commands.md)
- [终端界面](tui.md)
- [CLI 与 TUI 概览](index.md)
- [开发工作流](../../../../akari-bot-core/akaribot/core/docs/development-workflow.md)
