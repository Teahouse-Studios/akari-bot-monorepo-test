# captcha

此模块用于通过按钮验证码验证新加入 QQ 群聊的成员，并在验证通过后自动解除禁止发言。 <DocHint label="失败处理" kind="rule" text="若成员作答错误或超时未完成，机器人默认保持禁止发言状态，也可按群聊设置自动移出该成员。" />

## 命令

### `captcha token`

<CommandUsage usage="captcha token <token> [<answer>]" :params="['token=入群验证的令牌', 'answer=所选答案，点击按钮时自动附带']" permission="public" platforms="QQBot" />

此命令用于提交入群验证的令牌，点击入群消息的按钮时所选答案会随命令一并提交。 <DocHint label="执行限制" kind="rule" text="此命令是 `captcha` 的免启用命令，即使当前场景未启用 `captcha` 模块也可以直接执行。\n验证令牌仅限被禁止发言的成员本人使用。" /> <DocHint label="异常提示" kind="detail" text="若令牌不存在、已失效、已被使用或不属于发送者，机器人会返回对应提示。" />

### `captcha kick`

<CommandUsage usage="captcha kick (true|false)" :params="['true|false=启用或停用验证失败或超时后移出成员']" permission="admin" platforms="QQBot|Group" />

此命令用于设置是否在成员作答错误或超时未验证时将其移出群聊，默认停用。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~captcha kick true' },
    {
      role: 'bot',
      key: 'captcha.message.kick.enable',
      hint: { label: '移出时机', kind: 'rule', text: '启用后，若成员作答错误，机器人会在发送失败提示 5 秒后将该成员移出群聊。\n超时未验证的成员同样会被移出群聊，若缺少群成员管理权限，机器人会提示群管理员人工处理。' },
    },
  ]"
/>

### `captcha timeout`

<CommandUsage usage="captcha timeout [<minutes>]" :params="['minutes=超时时长，单位为分钟，范围 1 至 10080']" permission="admin" platforms="QQBot|Group" />

此命令用于查看或设置当前群聊的入群验证超时时长。

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~captcha timeout' },
    { role: 'bot', key: 'captcha.message.timeout.current', params: { minutes: 60 }, hint: { label: '默认值', kind: 'detail', text: '未传入 `minutes` 时，机器人会返回当前超时时长，默认值为 60 分钟。' } },
    { role: 'user', text: '~captcha timeout 30' },
    { role: 'bot', key: 'captcha.message.timeout.set', params: { minutes: 30 }, hint: { label: '取值范围', kind: 'limit', text: '传入 `minutes` 时，取值范围为 1 至 10080 分钟（7 天）。' } },
  ]"
/>

## 验证流程

新成员入群时，机器人会先禁止该成员发言 30 天，再发送包含 15 个选项的验证按钮消息。 <DocHint label="跳过条件" kind="rule" text="已通过验证或已有未完成验证记录的成员会跳过验证流程。" /> <DocHint label="退群清理" kind="rule" text="成员退出群聊后，机器人会清除其在该群聊中的未完成验证记录与已通过记录，再次入群时需要重新验证。" />

等待验证期间，机器人每分钟检查 1 次待验证记录。 <DocHint label="进度提醒" kind="detail" text="经过超时时长的 10%、50% 与 90% 时，机器人会提醒成员完成验证。" /> <DocHint label="超时处理" kind="rule" text="超过超时时长仍未完成时，记录标记为超时失效，若已启用自动移出则尝试移出该成员并发送通知。" />

验证题目支持 2 种模式：

- 数字模式（默认）：题目为 1 至 100 的随机数字，附带 15 个不重复数字按钮（包含正确答案），每行 3 个。
- 表情模式：先发送 1 张手持物品的表情图片，再附带 15 个物品名称按钮。

表情素材少于 15 张时，表情模式会自动回退。 <DocHint label="回退条件" kind="detail" text="表情素材少于 15 张时，机器人自动回退至数字题目。" />

## 交互预览

### 数字模式

<ChatExample
  caption="数字模式：点击“64”通过验证。点击其他数字进入失败提示。示例仅展示部分按钮，实际生成 15 个数字。"
  :one-shot="true"
  :messages="[
    { role: 'bot', parts: ['@Akaribot: NextsTep ', { key: 'captcha.message.challenge', params: { answer: 64, command: '~captcha token ds6C9qzHsTvQnZ2NF_I9t3KX', minutes: 60 } }], markdown: true },
  ]"
  :buttons="[
    { label: '42', reply: { key: 'token.message.incorrect' } },
    { label: '60', reply: { key: 'token.message.incorrect' } },
    { label: '64', reply: { key: 'token.message.success' } },
    { label: '14', reply: { key: 'token.message.incorrect' } },
    { label: '98', reply: { key: 'token.message.incorrect' } },
  ]"
/>

### 表情模式

<ChatExample
  caption="表情模式：先发送手持物品的表情，再发送物品名称按钮。点击“麦克风”通过验证。示例仅展示部分按钮，实际生成 15 个名称。"
  :one-shot="true"
  :messages="[
    { role: 'bot', text: '![小可手持麦克风](microphone.gif){natural}' },
    { role: 'bot', parts: ['@Akaribot: NextsTep ', { key: 'captcha.message.emote_welcome' }, { key: 'captcha.message.emote_challenge', params: { bot_name: { key: 'bot_name' }, command: '~captcha token 49yqgZw-4xWRhfPHh9Q-N8UI', minutes: 60 } }], markdown: true },
  ]"
  :buttons="[
    { label: { key: 'captcha.emote.microphone' }, reply: { key: 'token.message.success' } },
    { label: { key: 'captcha.emote.popcorn' }, reply: { key: 'token.message.incorrect' } },
    { label: { key: 'captcha.emote.button' }, reply: { key: 'token.message.incorrect' } },
    { label: { key: 'captcha.emote.knife_and_fork' }, reply: { key: 'token.message.incorrect' } },
    { label: { key: 'captcha.emote.guitar' }, reply: { key: 'token.message.incorrect' } },
  ]"
/>
