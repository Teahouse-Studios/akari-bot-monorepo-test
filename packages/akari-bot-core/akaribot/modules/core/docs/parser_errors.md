---
order: 32
submenu: 钩子
---

# parser_errors

此模块用于统一处理命令与正则表达式抛出的异常，当前区分 <DocMetric name="core.parser_errors" /> 类反馈路径：

<FactList source="core.parser_errors" />

错误详情按平台能力渲染，平台支持 Markdown 时使用代码块，其他平台以纯文本输出。<DocHint kind="detail" label="附带内容" text="启用表情且支持图片时附带随机表情。错误报告发送至 `report_targets` 与 SMTP。" /><DocHint kind="detail" label="Hook 复用" text="提供带名称的 Hook `format_error_detail`，供 RPC 错误报告复用。" />
