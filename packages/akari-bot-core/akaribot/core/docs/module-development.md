---
title: 模块开发
order: 10
tab_group: module-development
tab_label: 基础
---

# 模块开发

以示例模块 `greet` 为线索，从生成脚手架开始，依次完成命令语法扩展与基础多轮对话。

阅读前建议具备 Python 异步编程基础，并已通过[核心运行时](index.md)了解整体结构。

## 第一步：创建最小模块 `greet`

### 准备工作

打开终端进入实例目录，运行以下命令启动终端界面：

```bash
akaribot tui
```

点击侧边栏的“开发”（或按 `Ctrl+←` / `Ctrl+→` 键切换页面），查看当前实例与已安装包清单，按 `n` 键打开“新建包”对话框。

![开发页：上方为实例与工作区信息，中间为已安装包的清单，底部为操作按钮与所选包的详情](assets/tui-dev-packages.png)

### 生成模块脚手架

![新建包对话框：名称、类型与目标目录，下方为生成选项](assets/tui-dev-new-package.png)

按以下内容填写对话框：

| 字段 | 本次填写 | 说明 |
| --- | --- | --- |
| 名称 | `greet` | 模块名称，建议使用小写字母、数字和下划线，禁止包含空格或斜杠 |
| 类型 | 模块 | 保持默认值“模块” |
| 目标目录 | `akari-modules` | 相对工作区根目录（未配置时相对实例根目录），生成 `akari-bot-module-greet/` |
| 生成配置 | 未勾选 | 后续按需补充 `config.py` |
| 生成数据库 | 未勾选 | 后续按需补充 `database/` |
| 生成测试 | 勾选 | 保留一条默认集成测试 |

按 `Tab` 键切换输入项，按 `Space` 键切换复选框，按 `Enter` 键提交（按 `Esc` 键取消）。生成完成后按 `o` 键可查看完整日志。

生成的目录结构如下：

```text
akari-modules/akari-bot-module-greet/
  .github/workflows/publish.yml
  README.md
  akaribot/modules/greet/__init__.py
  akaribot/modules/greet/locales/zh_cn.json
  akaribot/modules/greet/manifest.toml
  pyproject.toml
  tests/test_greet.py
```

各文件用途如下：

| 文件 | 用途 |
| --- | --- |
| `pyproject.toml` | 包名、依赖与 `akaribot.modules` 入口点 |
| `manifest.toml` | 包清单，声明语言目录与提供的模块名称 |
| `akaribot/modules/greet/__init__.py` | 模块声明与默认命令实现 |
| `locales/zh_cn.json` | 帮助文本与回复文案 |
| `tests/test_greet.py` | 核对默认命令回复的集成测试 |
| `README.md` | 包的安装、命令与结构说明 |
| `.github/workflows/publish.yml` | 推送版本标签后发布至 PyPI 的工作流 |

### 编写模块代码

`akaribot/modules/greet/__init__.py` 的初始内容如下：

```python
"""greet 模块。"""

from akaribot.core.api import (
    Bot,
    I18NContext,
    module,
)

greet = module(
    "greet",
    desc="{I18N:greet.help.desc}",
)


@greet.command()
async def _(msg: Bot.MessageSession):
    await msg.finish(I18NContext("greet.message.hello"))
```

说明：

- `module()` 声明模块名称与帮助简介。
- `@greet.command()` 未传入模板时注册默认命令，调用形式为 <CommandInline command="greet" />。
- `msg.finish()` 发送 `I18NContext` 渲染的本地化文案并结束当前会话。

打开 `locales/zh_cn.json`，将默认问候语修改为中文。

示例：

```json
{
    "greet.help": "执行 greet 的默认命令。",
    "greet.help.desc": "greet 模块。",
    "greet.message.hello": "你好，世界！"
}
```

若生成时勾选了测试，`tests/test_greet.py` 会通过 `HasI18N("greet.message.hello")` 按本地化键名验证回复。调整 `locales/zh_cn.json` 中的文案措辞时无需修改该测试，仅当键名变更时才需要同步更新用例。

示例：

```python
from akaribot.testing import HasI18N, Tester, func_case


@func_case
async def test_greet_default(tester: Tester):
    """default 命令返回预期文案。"""
    await tester.integrate(
        "~greet",
        HasI18N("greet.message.hello"),
        "greet 的 default 命令应返回预期文案",
    )
    return tester
```

### 安装模块

在 TUI 中切换至侧边栏“模块”页面。

![模块页：搜索 greet 后，右侧显示包、安装状态与加载状态](assets/tui-modules-greet.png)

1. 按 `i` 键打开安装对话框，输入输出区显示的包绝对路径。
2. 选择“下一步”并选用“可编辑安装本地目录”。可编辑安装直接引用源码，后续修改代码无需重复安装。
3. 实例运行时模块会自动加载，未运行时在下次启动时加载。

### 启用验证

在聊天中由场景管理员发送 <CommandInline command="module enable greet" /> 启用模块。修改源码后可重启实例，或由超级用户执行 <CommandInline command="module reload greet" /> 立即重载。

启用后在聊天中测试效果。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~module enable greet', hint: { label: '权限', kind: 'rule', text: '非基础模块需要由场景管理员在当前场景启用后才可响应命令。' } },
    { role: 'bot', key: 'core.message.module.enable.success', params: { module: 'greet' } },
    { role: 'user', text: '~greet', hint: { label: '默认命令', kind: 'detail', text: '触发未传模板的 `@greet.command()` 默认处理函数。' } },
    { role: 'bot', text: '你好，世界！' },
  ]"
/>

若发送 <CommandInline command="greet" /> 后没有回复，按以下内容自查：

- **是否确认模块已安装？** 在 TUI“模块”页按 `/` 键搜索 `greet`，核对安装与加载状态。
- **是否确认模块已启用？** 在会话中发送 <CommandInline command="module list" /> 查看当前场景的启用状态。
- **是否确认模块已重载？** 修改代码或文案后，需要执行 <CommandInline command="module reload greet" /> 或重启实例。

## 第二步：扩展命令语法

接下来给 `greet` 加一个别名 `hi`，并注册带位置参数与可选标志的命令。

先在 `module()` 中补充 `alias`：

```python
from akaribot.core.api import Bot, I18NContext, module

greet = module(
    "greet",
    alias=["hi"],
    desc="{I18N:greet.help.desc}",
)
```

再使用 `@greet.command()` 注册命令模板：

```python
@greet.command("<name> [--loud] {{I18N:greet.help.target}}")
async def _(msg: Bot.MessageSession, name: str, loud: bool = False):
    key = "greet.message.hello_loud" if loud else "greet.message.hello_target"
    await msg.finish(I18NContext(key, name=name))
```

在聊天中可以按以下方式触发（也支持直接使用别名 <CommandInline command="hi" />）。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~greet 小可', hint: { label: '位置参数', kind: 'detail', text: '`小可` 映射至命令模板中的 `<name>` 参数，默认 `loud=False`。' } },
    { role: 'bot', text: '你好，小可！' },
    { role: 'user', text: '~hi 小可 --loud', hints: [{ label: '模块别名', kind: 'tip', text: '`hi` 是 `greet` 的模块别名。' }, { label: '布尔选项', kind: 'detail', text: '`--loud` 将布尔参数 `loud` 解析为 `True`。' }] },
    { role: 'bot', text: '你好，小可！！！欢迎来到这里！' },
  ]"
/>

### 模板语法

- `<name>`：位置参数，映射至同名函数参数，未传入时使用默认值或 `None`。
- `[flag]`：标志选项，标注为 `bool` 时解析为布尔值。
- `[-b]`、`[--foo <bar>]`：以连字符开头的选项，`-l` 与 `--l` 等价，名称中的下划线自动按连字符匹配。 <DocHint label="参数绑定" kind="detail" text="仅包含单个子参数时可直接以子参数名接收，无法作为标识符的元素使用 `Annotated[类型, Param('<名字>')]` 标注。" />
- `(a|b)` 与 `[a|b]`：互斥字面量选项，圆括号表示必选，方括号表示可省略。 <DocHint label="类型标注" kind="detail" text="使用 `Annotated[T, Choice()]` 标注参数类型，解析后自动按类型 `T` 转换。" /> <DocHint label="旧版兼容" kind="detail" text="仍兼容旧版 `Choice(T)` 与 `Param('<名字>', 类型)`，新代码请用 `Annotated`。" />
- `{{I18N:key}}`：置于模板末尾的帮助文案键，仅由帮助系统读取。

### 参数规则

- 类型转换与优先级：`int`、`float`、`bool` 按函数标注自动转换，失败时抛出 `InvalidCommandFormatError`。 <DocHint label="多模板" kind="detail" text="单个命令可注册多个模板，通过 `priority` 控制匹配优先级（数值越大越优先）。" /> <DocHint label="自动注入" kind="detail" text="标注为 `Bot.MessageSession` 的参数由框架自动注入，解析结果同时保存在 `msg.parsed_msg`。" />
- 并发与启用开关：声明 `parallel=True` 可跳过执行锁，声明 `available_without_enable=True` 可在未启用场景内触发。 <DocHint label="适用边界" kind="rule" text="`parallel=True` 允许与同一用户的其他命令并行执行。\n非基础模块默认需要在场景中启用后才可调用。" />

以下示例展示未启用即可触发的命令声明：

```python
@greet.command("verify <token> {{I18N:greet.help.verify}}", available_without_enable=True)
async def _(msg: Bot.MessageSession, token: str):
    ...
```

### `module()` 常用参数速查

| 参数 | 说明 |
| --- | --- |
| `module_name` | 命令首词，同时作为模块唯一标识 |
| `alias` | 别名，支持字符串、列表或 `{别名: 完整命令}` 映射 |
| `desc` / `hidden` | 帮助简介与隐藏标记 |
| `recommend_modules` / `base` / `load` | 推荐模块、强制启用（基础模块）与加载开关 |
| `rss` / `regex` / `event` | 声明依赖的平台能力，影响场景是否允许启用 |
| `required_admin` / `required_superuser` / `required_base_superuser` | 模块级权限门槛 |
| `required_bot_permissions` | 启用前要求机器人具备的平台权限 |
| `suppress_invalid_prompt` / `available_for` / `exclude_from` | 提示开关与适用平台范围 |

模块是否存在在线文档由框架自动检测，包内存在 `docs/index.md` 时自动生效，无需在 `module()` 中手动声明。

## 第三步：基础多轮对话

命令需要追问确认或补充信息时，使用 `MessageSession` 提供的等待方法。本节先演示 `wait_confirm()` 与 `wait_next_message()`，`wait_reply()` 与 `wait_anyone()` 参见[模块开发（进阶）](module-development-advanced.md)。

| 方法 | 适用场景 | 返回值 |
| --- | --- | --- |
| `wait_confirm()` | 确认是或否 | `bool` |
| `wait_next_message()` | 收集同一用户的下一条消息 | `MessageSession` |
| `wait_reply()` | 要求用户引用提示消息回复 | `MessageSession` |
| `wait_anyone()` | 收集场景内任意成员的回复 | `MessageSession` |

等待方法默认超时 120 秒，超时、取消或重新获取锁失败时抛出 `WaitCancelException`。 <DocHint label="锁行为" kind="detail" text="等待期间释放执行锁，返回前重新获取。" /> <DocHint label="定时暂停" kind="tip" text="仅需定时暂停时调用 `await msg.sleep(3)`。" />

下面的示例共用这组导入：

```python
from akaribot.core.api import Bot, I18NContext, WaitCancelException
```

### 等待确认（<CommandInline command="greet reset" />）

清空用户的自定义问候语前，先通过 `wait_confirm()` 确认。不可逆操作可传入 `confirm_token`，要求用户原样回复这个口令。

示例：

```python
@greet.command("reset {{I18N:greet.help.reset}}")
async def _(msg: Bot.MessageSession):
    try:
        confirmed = await msg.wait_confirm(
            I18NContext("greet.message.reset.confirm"),
            timeout=60,
        )
    except WaitCancelException:
        await msg.finish(I18NContext("greet.message.timeout"))
        return
    if not confirmed:
        await msg.finish(I18NContext("greet.message.cancelled"))
        return
    await msg.finish(I18NContext("greet.message.reset.done"))
```

<ChatExample
  :messages="[
    { role: 'user', text: '~greet reset' },
    { role: 'bot', text: '确定要重置你的自定义问候语吗？（回复“是”确认，回复“否”取消）', hint: { label: '确认机制', kind: 'rule', text: '传入 `confirm_token` 时要求原样回复这个口令，未传入时接受常规确认词。' } },
    { role: 'user', text: '是' },
    { role: 'bot', text: '已重置为默认问候语。' },
  ]"
/>

### 收集下一条消息（<CommandInline command="greet rename" />）

调用 `wait_next_message()` 收集用户在下一条消息中输入的称呼。等待期间用户发送的其他命令仍会正常执行，等待状态会持续保持，直至收到非命令消息或超时。

示例：

```python
@greet.command("rename {{I18N:greet.help.rename}}")
async def _(msg: Bot.MessageSession):
    try:
        reply = await msg.wait_next_message(
            I18NContext("greet.message.rename.prompt"),
            delete=True,
            timeout=60,
        )
    except WaitCancelException:
        await msg.finish(I18NContext("greet.message.timeout"))
        return
    name = reply.as_display(text_only=True).strip()
    if not name:
        await msg.finish(I18NContext("greet.message.rename.empty"))
        return
    await msg.finish(I18NContext("greet.message.rename.done", name=name))
```

<ChatExample
  :messages="[
    { role: 'user', text: '~greet rename' },
    { role: 'bot', text: '请直接发送你希望机器人使用的称呼（60 秒内有效）。', hint: { label: '等待行为', kind: 'detail', text: '等待期间该用户发送的其他命令仍会正常执行，直至收到非命令消息或超时。' } },
    { role: 'user', text: '星尘' },
    { role: 'bot', text: '好的，之后我会称呼你为“星尘”！' },
  ]"
/>

<NoticeBox type="warning" title="等待异常">

`WaitCancelException` 与 `SessionFinished` 继承自 `BaseException`，`except Exception` 无法捕获。

等待超时、用户取消与会话结束需要分别捕获处理。

</NoticeBox>

## 进阶阅读

- 引用回复、任意成员抢答、正则匹配、定时推送、Hook、平台事件与完整包清单，参见[模块开发（进阶）](module-development-advanced.md)。
- 发送、等待、消息链与消息元素的完整参数说明，参见[消息 API](message-api.md)。
