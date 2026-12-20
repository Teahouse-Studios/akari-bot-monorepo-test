# mcserver

此模块可以查询 Minecraft：Java 版与基岩版服务器的简介（MOTD）、在线人数、版本与游戏模式。

## 命令

### `mcserver`

<CommandUsage usage="mcserver <address:port> [-r] [-p]" :params="['address:port=服务器地址，可带端口']" permission="public" :options="[{flag: '-r', desc: '保留原始格式，返回内容不去除 § 颜色代码。'}, {flag: '-p', desc: '在 Java 版结果中附加在线玩家名单，基岩版查询不返回名单。'}]" :aliases="['server']" />

此命令并行查询指定地址的 Java 版与基岩版服务器，并返回任意有响应版本的 MOTD、在线人数、版本与游戏模式。<DocHint label="默认端口" kind="detail" text="省略端口时，Java 版默认使用 `25565`，基岩版默认使用 `19132`。" />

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
      hint: { label: '拦截范围', kind: 'limit', text: '拒绝查询 `localhost`、`192.168.*`、`172.16.*` 至 `172.31.*`、`10.*`、`127.*` 与 `0.0.0.*`。' },
    },
  ]"
/>
