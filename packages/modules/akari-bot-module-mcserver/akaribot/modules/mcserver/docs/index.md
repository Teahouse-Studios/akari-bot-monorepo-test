# mcserver

查询 Minecraft：Java 版与基岩版服务器的简介（MOTD）、在线人数、版本与游戏模式。

## 命令

### `mcserver`

<CommandUsage usage="mcserver <address:port> [-r] [-p]" :params="['address:port=服务器地址，可带端口']" permission="public" :options="[{flag: '-r', desc: '保留原始格式，返回内容不去除 § 颜色代码。'}, {flag: '-p', desc: '在 Java 版结果中附加在线玩家名单，基岩版查询不返回名单。'}]" :aliases="['server']" />

并行查询指定地址的 Java 版与基岩版服务器，并返回任意有响应版本的 MOTD、在线人数、版本与游戏模式。<DocHint label="默认端口" kind="detail" text="省略端口时，Java 版默认使用 `25565`，基岩版默认使用 `19132`。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~mcserver mc.hypixel.net' },
    {
      role: 'bot',
      lines: [
        '[JE]',
        'Hypixel Network [1.8/26.3]',
        { parts: [{ key: 'server.message.player' }, '19399 / 200000'] },
      ],
    },
    { role: 'divider', text: '保留格式并列出在线玩家（-r / -p）' },
    { role: 'user', text: '~mcserver play.example.net -r -p' },
    {
      role: 'bot',
      lines: [
        '[JE]',
        '§aExample Survival §7[1.21.4]',
        { parts: [{ key: 'server.message.player' }, '2 / 20'] },
        { key: 'server.message.player.current' },
        'Steve',
        'Alex',
        { parts: [{ key: 'server.message.version' }, 'Paper 1.21.4'] },
      ],
      hint: { label: '选项效果', kind: 'detail', text: '`-r` 保留 MOTD 中的 `§` 颜色代码，`-p` 在 Java 版查询结果中附加在线玩家样本名单。' },
    },
    { role: 'divider', text: '无响应与地址拦截' },
    { role: 'user', text: '~mcserver offline.hypixel.net' },
    {
      role: 'bot',
      key: 'server.message.not_found',
      hint: { label: '判定条件', kind: 'detail', text: 'Java 版与基岩版均无响应时返回此提示。' },
    },
    { role: 'user', text: '~mcserver 127.0.0.1' },
    {
      role: 'bot',
      key: 'server.message.local_address',
      hint: { label: '拦截范围', kind: 'limit', text: '拒绝查询 `localhost` 与局域网保留地址，查看本机服务器状态时请直接打开游戏客户端。' },
    },
  ]"
/>
