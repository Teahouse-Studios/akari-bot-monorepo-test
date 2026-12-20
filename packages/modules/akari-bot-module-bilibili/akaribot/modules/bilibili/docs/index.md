# bilibili

此模块可以按 BV 号、AV 号或短链接查询哔哩哔哩视频，也支持在聊天消息中自动识别并查询。 <DocHint label="返回字段" kind="detail" text="默认结果包含标题、分区、UP 主与发布时间。\n指定 `-i` 选项时还会补充 UP 主粉丝数、视频简介，以及播放、弹幕、评论、点赞、投币、收藏与分享数。" />

## 命令

### `bilibili`

<CommandUsage :usage="['bilibili <bid> [-i]', 'bilibili <bid>']" :params="['bid=视频 BV 号或 AV 号']" permission="public" :options="[{flag: '-i', desc: '获取详细信息。'}]" :aliases="['bili']" />

此命令用于按 BV 号或 AV 号查询单个视频。 <DocHint label="编号规则" kind="rule" text="`<bid>` 必须以 `BV` 或 `AV` 开头，不区分大小写，例如 `av123456`。" /> <DocHint label="平台差异" kind="limit" text="在 Discord 平台中，此命令固定以包含详细信息的 Embed 卡片形式输出，且频道会话不支持 `-i` 选项。\n在其他平台中，此命令输出封面图片、视频链接与文本信息。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~bilibili BV1aTWm6jEL8' },
    { role: 'bot', key: 'bilibili.message', params: { title: '《原神》过场动画-「岩与契约」', tname: '手机游戏', owner: '原神', time: '2024-02-01 12:00:00' } },
    { role: 'divider', text: '详细信息' },
    { role: 'user', text: '~bilibili BV1aTWm6jEL8 -i' },
    {
      role: 'bot',
      key: 'bilibili.message.detail',
      params: {
        title: '《原神》过场动画-「岩与契约」',
        pages: { key: 'message.brackets', params: { msg: '2P' } },
        tname: '手机游戏',
        owner: '原神',
        fans: '8120000',
        desc: '岩王帝君与璃月港的契约故事……',
        view: '12500000',
        danmaku: '42000',
        reply: '18500',
        like: '680000',
        coin: '210000',
        favorite: '195000',
        share: '54000',
        time: '2024-02-01 12:00:00',
      },
      hint: { label: '格式细节', kind: 'detail', text: '详细信息与 Embed 卡片中的视频简介截断至 100 个字符。\n若视频包含多个分 P，机器人会在标题后标注分 P 数量。' },
    },
    { role: 'divider', text: '异常分支' },
    { role: 'user', text: '~bilibili 123456' },
    {
      role: 'bot',
      key: 'bilibili.message.invalid',
      hint: { label: '其他错误', kind: 'detail', text: '视频不存在、获取信息失败或请求被安全风控策略拦截时，机器人会分别返回对应提示。' },
    },
  ]"
/>

## 正则触发

当聊天消息符合正则规则时，机器人会自动查询对应视频并逐条发送结果。 <DocHint label="处理上限" kind="limit" text="同一条消息中，每条规则最多处理前 5 个匹配项。" /> <DocHint label="触发边界" kind="rule" text="前 2 条规则仅对纯文本消息生效，短链接规则对图文消息同样生效。\n触发短链接规则时，机器人不显示“正在输入”状态，并在短链接解析失败时静默跳过。" />

支持的匹配规则如下：

- `av` 后接数字：查询 AV 号对应的视频，不区分大小写。
- `BV` 后接 10 位字符：查询 BV 号对应的视频。
- `b23.tv`、`bili22.cn`、`bili33.cn`、`bili2233.cn` 短链接：解析跳转地址后查询，支持携带协议前缀。
