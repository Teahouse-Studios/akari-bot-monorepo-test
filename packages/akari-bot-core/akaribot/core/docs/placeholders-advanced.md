---
title: 占位符（进阶）
order: 71
tab_group: placeholders
tab_label: 进阶
---

# 占位符（进阶）

本文说明 KE 码、I18N 标记与 AT 码的详细参数、解析顺序与转义规则。基础写法参见[占位符](placeholders.md)。

## 解析顺序

<NoticeBox type="warning" title="解析顺序与嵌套">

纯文本先由 `Locale.t_str()` 替换 I18N 标记，再由 `match_kecode()` 解析 KE 码。AT 码则在发送阶段直接由平台适配器渲染。

KE 码与 I18N 标记可以互相嵌套，参数值中的结构字符必须按本页的转义规则处理。

</NoticeBox>

## KE 码参数

核心解析器当前支持 <DocMetric name="core.ke_codes" /> 种 KE 码类型：

<FactList source="core.ke_codes" />

说明：

- 所有参数值解析前都会执行 HTML 实体反转义。 <DocHint label="URL 解码" kind="detail" text="`plain`、`markdown`、`card`、`url`、`action_text` 与按钮的文本参数还会执行 URL 解码。" />
- 行内提及用户建议使用 AT 码。
- `button` 默认仅发送者可点击（可设 `permission=all`），`click_limit=0` 表示不限制点击次数。
- `button_frame` 的 `data` 建议由 `ButtonFrameElement.kecode()` 生成。 <DocHint label="截断风险" kind="limit" text="参数值中应避免直接出现 `[KE:`，否则解析器扫描消息块时会在该处提前截断。" />

## I18N 标记参数

`{I18N:...}` 由 `Locale.t_str()` 递归展开。 <DocHint label="深度上限" kind="limit" text="递归展开深度上限为 10 层。" />

说明：

- 键名不可包含空白字符、逗号或花括号。 <DocHint label="参数格式" kind="rule" text="参数名必须匹配 `\w+`，参数值不可直接包含逗号（使用 `&#44;` 转义）。" />
- `{I18N:...}` 在字符串内直接替换文本，`[KE:i18n]` 则生成独立的 `I18NContextElement`。在 Python 代码中建议直接使用 `I18NContext("键名", ...)`。

## AT 码解析

AT 码支持在客户端与用户 ID 之间附带子平台段。 <DocHint label="子平台解析" kind="detail" text="附带子平台段时，解析器提取最后一段作为用户 ID。" />

说明：

- 客户端与当前平台不一致时原样保留文本，用户 ID 非纯数字时按全体提及处理。
- 相邻的 AT 码会合并为一次提及。 <DocHint label="合并规则" kind="limit" text="合并时仅保留最后一个 ID。需要分别提及时，请在两者之间插入文本分隔。" />

## 转义规则

拼接用户输入或包含特殊符号的参数值时，必须将结构字符转换为 HTML 实体，对应表如下：

| 字符 | 实体 |
| --- | --- |
| `&` | `&amp;` |
| `,` | `&#44;` |
| `[` / `]` | `&#91;` / `&#93;` |
| `{` / `}` | `&#123;` / `&#125;` |
| `<` / `>` | `&lt;` / `&gt;` |

示例：

```text
[KE:plain,text=&#91;示例&#93;&#44;含逗号]
{I18N:core.message.brackets,msg=a&#44;b}
```

AT 码不支持转义语法，ID 中应避免包含 `|` 与 `>`。Python 代码中可调用 `escape_special_char()` 转义 KE 码参数。

## 相关文档

- Python 消息元素的构造方式，参见[消息 API（进阶）](message-api-advanced.md#消息元素)。
- 本地化键与语言文件的维护方式，参见[本地化](i18n.md)。
