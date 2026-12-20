# image

此模块用于将包含透明背景的图片填充为白色背景。

## 命令

### `image fillwhite`

<CommandUsage usage="image fillwhite ..." permission="superuser" />

此命令用于将包含透明背景的图片填充为白色背景。 <DocHint label="输入规则" kind="rule" text="发送命令时可直接附带 1 张或多张图片，机器人会忽略其余文本内容。\n发送多张图片时，机器人按序号在同一条消息中依次返回每张图片的处理结果。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~image fillwhite' },
    { role: 'bot', key: 'image.fillwhite.send.a.image', hint: { label: '等待补发', kind: 'detail', text: '当前消息未包含图片时，机器人会等待接收下一条消息。\n若下一条消息仍未包含图片，则提示未找到图片并中止操作。' } },
    { role: 'user', text: '[发送 1 张透明背景 PNG 图片]' },
    { role: 'bot', text: '[返回填充白色背景后的图片]', hint: { label: '无透明通道', kind: 'limit', text: '若图片未包含透明通道，机器人会跳过转换，并提示无法检测到透明通道。' } },
  ]"
/>
