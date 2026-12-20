---
title: 消息 API（进阶）
order: 21
tab_group: message-api
tab_label: 进阶
---

# 消息 API（进阶）

本文说明 `MessageChain` 运算、内置消息元素、合并转发节点与平台自动回退规则。会话对象与收发方法参见[消息 API](message-api.md)。

## 消息链

`MessageChain` 用于组合与操作消息元素，常用方法如下：

| 方法或运算 | 参数 | 说明 |
| --- | --- | --- |
| `MessageChain.assign(elements)` | 字符串、元素、列表或消息链 | 构造消息链 <DocHint label="副本提醒" kind="tip" text="传入已有消息链时原样返回，需要独立副本时请调用 `copy()`。" /> |
| `append()` / `insert()` / `remove()` | 元素或纯字符串（`insert` 需要 `index`） | 追加、插入（字符串自动转换为 `PlainElement`）或删除元素 |
| `extend()` / `copy()` | 另一条消息链或元素列表 / 无 | 原地拼接或复制 |
| `contains()` / `only()` / `in` | 元素类型或类型元组 | 检查包含或唯一类型 <DocHint label="类型约束" kind="limit" text="`in` 仅接受元素类型，传入实例抛出 `TypeError`。" /> |
| `+` / `+=` | `MessageChain`、元素列表或单个元素 | 返回深拷贝的新消息链或原地追加 <DocHint label="类型限制" kind="limit" text="不支持直接拼接纯字符串。" /> |
| `to_str(text_only=True)` | `text_only`、`element_filter`、`connector` | 序列化为文本 <DocHint label="默认值差异" kind="detail" text="`to_str()` 默认 `text_only=True`，而 `as_display()` 默认为 `False`。" /> |

示例：

```python
from akaribot.core.api import Image, MessageChain, Plain

chain = MessageChain.assign([Plain("标题"), Image("https://example.com/cover.png")])
chain += Plain("\n结尾")
text = chain.to_str(text_only=True)
```

多平台与多语言消息链会在发送阶段自动匹配：

- `PlatformMessageChain.assign(mapping)`：按 `session_info.target_from` 匹配，未匹配时回退至 `default`。
- `I18NMessageChain.assign(mapping)`：按 `session_info.locale.locale` 匹配。 <DocHint label="必填项" kind="rule" text="映射必须包含 `default` 项，否则抛出 `ValueError`。" />

## 消息元素

核心框架提供 <DocMetric name="core.message_elements" /> 个消息元素构造器：

<FactList source="core.message_elements" />

<NoticeBox type="warning">

`Plain`、`Image`、`Embed` 等名称绑定的是对应元素的 `assign` 类方法。

判断元素类型时请使用 `PlainElement`、`ImageElement`、`EmbedElement` 等真实类。

</NoticeBox>

### 合并转发节点

`MessageNodes.assign(values, name=None)` 将多条 `MessageChain` 组合为转发消息节点，支持直接传入 `send_message()`。

示例：

```python
from akaribot.core.api import MessageChain, MessageNodes, Plain

nodes = MessageNodes.assign([
    MessageChain.assign([Plain("第一条")]),
    MessageChain.assign([Plain("第二条")]),
])
await msg.send_message(nodes)
```

### 自动回退

发送阶段，框架会按目标平台能力自动回退，对应规则如下：

| 元素 | 所需平台能力 | 不支持时的回退行为 |
| --- | --- | --- |
| `Markdown` | `support_markdown` | 转换为纯文本 |
| `Embed` | `support_embed` | 转换为图文混排 |
| `ActionText` | `support_action_text` | 转换为纯文本 |
| `Button` / `ButtonFrame` | `support_button` | 过滤移除 |
| `MessageNodes` | `support_handle_message_nodes` | 合成渲染为图片 |

发送路径还内置空消息链与安全检查回退。 <DocHint label="回退键名" kind="detail" text="空消息链替换为 `error.message.chain.empty`，敏感内容替换为 `error.message.chain.unsafe`。" />

## 相关文档

- 纯文本嵌入 KE 码、I18N 标记与 AT 码的用法，参见[占位符](placeholders.md)。
- 本地化键名与插值规则，参见[本地化](i18n.md)。
- 核心全部公开导出清单，参见[公开 API](public-api.md)。
