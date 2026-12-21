---
order: 12
---

# module

查看模块清单，控制模块在当前场景中的启用与停用，或全局加载、重载与卸载模块。<DocHint kind="rule" label="权限分层" text="`list` 对所有用户公开，`enable`/`disable` 需要场景管理员权限，`load`/`reload`/`unload` 需要超级用户权限。" />

## 模块列表

### `module list`

<CommandUsage usage="module list [--legacy] [--img]" permission="public" :options="[{flag: '--legacy', desc: '强制使用文本模式'}, {flag: '--img', desc: '强制使用图片模式'}]" />

列出当前平台可用的模块及其启用状态。<DocHint kind="detail" label="输出模式" text="默认以图片表格呈现，指定 `--legacy` 时使用文本表格呈现。" />

<ChatExample
  :image-width="720"
  :messages="[
    { role: 'user', text: '~module list --legacy' },
    {
      role: 'bot',
      lines: [
        { key: 'core.message.help.legacy.availables' },
        '🔐 arcaea | 🔐 cytoid | 🔐 dice | 🔐 hitokoto',
        { key: 'core.message.help.detail', params: { cmd: '~help ' } },
      ],
    },
    { role: 'divider', text: '强制图片模式（--img）' },
    { role: 'user', text: '~module list --img' },
    { role: 'bot', text: '![模块列表（示例数据）](help-modules.png)' },
  ]"
/>

## 场景开关管理

### `module enable`

<CommandUsage usage="module enable <module>..." :params="['module=要启用的模块名，可给出多个']" permission="admin" :aliases="['enable']" />

在当前场景中启用指定模块，一次可以指定多个模块名称。<DocHint kind="rule" label="启用前检查" text="启用前检查平台能力（正则、事件、RSS）与机器人权限，缺失时提示具体原因。\n模块声明推荐模块时，机器人随后询问是否一并启用。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~module enable dice' },
    { role: 'bot', key: 'core.message.module.enable.success', params: { module: 'dice' } },
  ]"
/>

### `module enable all`

<CommandUsage usage="module enable all" permission="admin" :aliases="['enable all']" />

启用当前场景内全部可启用的模块。<DocHint kind="rule" label="跳过范围" text="基础模块、隐藏模块、仅超级用户授权使用的模块，以及当前平台不支持或缺少机器人权限的模块会被跳过。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~module enable all' },
    {
      role: 'bot',
      lines: [
        { key: 'core.message.module.enable.success', params: { module: 'arcaea' } },
        { key: 'core.message.module.enable.success', params: { module: 'dice' } },
        { key: 'core.message.module.enable.success', params: { module: 'hitokoto' } },
      ],
    },
  ]"
/>

### `module disable`

<CommandUsage usage="module disable <module>..." :params="['module=要停用的模块名，可给出多个']" permission="admin" :aliases="['disable']" />

在当前场景中停用指定模块，一次可以指定多个模块名称。<DocHint kind="limit" label="基础模块保护" text="基础模块不可停用，指定时会返回提示并保留当前场景配置。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~module disable dice' },
    { role: 'bot', key: 'core.message.module.disable.success', params: { module: 'dice' } },
  ]"
/>

### `module disable all`

<CommandUsage usage="module disable all" permission="admin" :aliases="['disable all']" />

停用当前场景内全部可停用的模块。<DocHint kind="rule" label="跳过范围" text="基础模块、隐藏模块以及仅超级用户授权使用的模块会被跳过。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~module disable all' },
    {
      role: 'bot',
      lines: [
        { key: 'core.message.module.disable.success', params: { module: 'arcaea' } },
        { key: 'core.message.module.disable.success', params: { module: 'dice' } },
        { key: 'core.message.module.disable.success', params: { module: 'hitokoto' } },
      ],
    },
  ]"
/>

## 全局加载管理

### `module load`

<CommandUsage usage="module load <module>..." :params="['module=要加载的模块名，可给出多个']" permission="superuser" :aliases="['load']" />

加载已卸载的模块，对所有场景生效。

<ChatExample
  :messages="[
    { role: 'user', text: '~module load dice' },
    { role: 'bot', key: 'core.message.module.load.success', params: { module: 'dice' } },
  ]"
/>

### `module reload`

<CommandUsage usage="module reload <module>..." :params="['module=要重载的模块名，可给出多个']" permission="superuser" :aliases="['reload']" />

重新加载指定模块，依赖该模块的其他模块会一并重载。<DocHint kind="rule" label="影响范围确认" text="重载范围超出指定模块时，机器人会在执行前列出影响范围并请求确认。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~module reload dice' },
    {
      role: 'bot',
      lines: [
        { key: 'core.message.module.reload.success', params: { module: 'dice' } },
        { key: 'core.message.module.reload.no_more' },
      ],
    },
  ]"
/>

### `module unload`

<CommandUsage usage="module unload <module>..." :params="['module=要卸载的模块名，可给出多个']" permission="superuser" :aliases="['unload']" />

卸载已加载的模块，对所有场景生效。<DocHint kind="limit" label="基础模块保护" text="基础模块不可卸载。" />

<ChatExample
  :messages="[
    { role: 'user', text: '~module unload dice' },
    { role: 'bot', key: 'core.message.module.unload.success', params: { module: 'dice' } },
  ]"
/>
