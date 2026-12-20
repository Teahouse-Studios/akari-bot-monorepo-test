---
order: 23
---

# eval

> “凡是有可能出错的事，就一定会出错。”——爱德华·墨菲
>
> 该命令会在开发模式下直接执行任意 Python 表达式并跳过敏感内容检查，请仅在受控调试环境中使用。

在开发模式下执行 Python 表达式，常规模式不加载，命令仅限超级用户执行。

## 命令

### `eval`

<CommandUsage usage="eval <expr>" :params="['expr=要执行的 Python 表达式']" permission="superuser" />

此命令在包含 `msg` 与 `Bot` 的命名空间中执行表达式，结果以纯文本返回且跳过敏感内容检查。

表达式抛出异常时，框架会将其包装为 `NoReportException` 并直接回显，跳过错误上报流程。
