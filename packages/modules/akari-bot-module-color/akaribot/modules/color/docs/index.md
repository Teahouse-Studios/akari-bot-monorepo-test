# color

此模块用于解析颜色代码与颜色名称，返回十六进制、RGB 与 HSL 3 种色彩表示形式，以及最接近的 CSS 与 Material Design 颜色名称。输出结果同时附带一张包含上述信息的色卡图片。

## 命令

### `color`

<CommandUsage usage="color [<color>]" :params="['color=颜色代码或颜色名称，省略则随机']" permission="public" :aliases="['colour']" />

此命令用于解析颜色代码与颜色名称，返回色值、最接近的 CSS 与 Material Design 颜色名称以及色卡图片，未提供参数时随机选取一种颜色。 <DocHint label="大小写规则" kind="rule" text="CSS 与 Material Design 颜色名称均区分大小写并要求精确匹配。\n十六进制颜色代码中的英文字母不区分大小写。" />

此命令支持以下输入形式：

- CSS 颜色名称，例如 `rebeccapurple`、`cornflowerblue`。
- Material Design 颜色名称，例如 `red-500`、`bluegrey-200`。
- 3 位或 6 位十六进制颜色代码，支持省略前缀 `#`，例如 `#f00`、`336699`。
- RGB 颜色代码，支持数值形式 `rgb(255, 0, 0)` 与百分比形式 `rgb(100%, 0%, 0%)`。
- HSL 颜色代码，支持 `hsl(0, 100%, 50%)` 与包含角度单位的形式 `hsl(0deg, 100%, 50%)`。

完整颜色名称清单参见[颜色名称表](colors.md)。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~color #ff0000' },
    {
      role: 'bot',
      lines: [
        'HEX：`#ff0000`',
        'RGB：`rgb(255, 0, 0)`',
        'HSL：`hsl(0, 100%, 50%)`',
        '![颜色卡](color-example.png)',
      ],
      hints: [
        { label: 'Embed 卡片', kind: 'detail', text: '查询结果以 Embed 卡片形式输出，包含十六进制、RGB、HSL 3 种色值、2 项颜色名称字段与色卡图片。' },
        { label: '标题匹配', kind: 'rule', text: '色值与名称表完全一致时标题显示为“CSS 颜色名称”或“Material Design 颜色名称”。\n未完全匹配时显示为“最相似的 CSS 颜色名称”或“最相似的 Material Design 颜色名称”。' },
      ],
    },
    { role: 'divider', text: '异常输入' },
    { role: 'user', text: '~color unknownblue' },
    { role: 'bot', key: 'color.message.invalid', hint: { label: '错误提示', kind: 'detail', text: '传入无法识别的颜色格式或未收录的颜色名称时返回错误提示。' } },
  ]"
/>
