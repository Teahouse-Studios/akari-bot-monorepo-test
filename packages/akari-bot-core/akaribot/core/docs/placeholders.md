---
title: 占位符
order: 70
tab_group: placeholders
tab_label: 基础
---

# 占位符

纯文本、配置或文案中需要内嵌图片、本地化文本或提及用户时，可以分别使用 KE 码、I18N 标记与 AT 码。

## 适用场景

在模块代码中，应优先使用 Python 消息元素类（例如 `Image`、`I18NContext`、`Mention`）构造消息链。

仅当需要在纯文本、配置文件或本地化文案中内嵌富媒体或提及元素时，才使用占位符。

3 种占位符的分工如下：

| 占位符 | 语法形式 | 用途 |
| --- | --- | --- |
| KE 码 | `[KE:类型,参数=值]` | 在文本中插入图片、语音、卡片、按钮等独立消息元素 |
| I18N 标记 | `{I18N:键名,参数=值}` | 在纯文本行内直接替换为指定本地化键的翻译结果 |
| AT 码 | `<AT:客户端\|用户 ID>` | 在文本行内提及指定用户，由平台适配器发送时渲染 |

## KE 码

语法为 `[KE:元素类型,参数1=值1,参数2=值2]`，元素类型不区分大小写。

示例：

```text
[KE:plain,text=hello]
[KE:image,path=https://example.com/a.png]
[KE:mention,userid=QQ|123456]
[KE:button,show=确定,value=confirm,permission=all]
```

## I18N 标记

语法为 `{I18N:键名,参数1=值1,参数2=值2}`，在字符串内直接替换为本地化文本。

示例：

```text
{I18N:core.message.brackets,msg=test}
```

## AT 码

语法为 `<AT:客户端|用户 ID>` 或 `<@:客户端|用户 ID>`，支持在中间附带子平台段。

示例：

```text
<AT:QQ|123456>
<@:Discord|123456>
<AT:QQ|guild|123456>
```

可使用 <CommandInline command="bind whoami" /> 查看当前账号的完整 ID，格式为 `客户端|平台 ID` 或 `客户端|子平台|平台 ID`。

## 进阶阅读

- 详细参数规则、解析顺序与转义规则，参见[占位符（进阶）](placeholders-advanced.md)。
- 标准 Python 消息元素的构造方式，参见[消息 API（进阶）](message-api-advanced.md#消息元素)。
