# whois

此模块用于查询域名的 WHOIS 注册信息。机器人按照响应中实际存在的字段，逐项展示域名、注册商、日期、DNS 服务器、邮箱、注册人与位置信息。

## 命令

### `whois`

<CommandUsage usage="whois <domain>" :params="['domain=要查询的域名']" permission="public" />

此命令用于查询域名的 WHOIS 注册信息，仅输出响应中实际存在的字段。<DocHint label="返回字段" kind="detail" text="按实际响应展示域名（小写）、注册商、WHOIS 服务器（小写）、更新日期、注册日期、截止日期（均按会话时区格式化）、DNS 服务器（去重、小写并以英文逗号分隔）、邮箱（去重）、DNSSEC、名称、组织、位置（由地址、城市、州或省、国家拼接生成）与邮编。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~whois minecraft.wiki' },
    {
      role: 'bot',
      lines: [
        { parts: [{ key: 'whois.message.domain_name' }, 'minecraft.wiki'] },
        { parts: [{ key: 'whois.message.registrar' }, 'Cloudflare, Inc.'] },
        { parts: [{ key: 'whois.message.whois_server' }, 'whois.nic.wiki'] },
      ],
    },
    { role: 'divider', text: '查询失败' },
    { role: 'user', text: '~whois invalid-domain-name' },
    {
      role: 'bot',
      key: 'whois.message.get_failed',
      hint: { label: '失败条件', kind: 'limit', text: '结果中域名为空或查询失败时返回此提示。' },
    },
  ]"
/>
