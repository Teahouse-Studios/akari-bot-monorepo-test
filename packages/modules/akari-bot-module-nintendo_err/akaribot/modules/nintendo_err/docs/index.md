# nintendo-err

此模块可以解析任天堂系列主机的错误代码、支持代码与结果代码，返回对应的模块、摘要与说明。若已收录官方支持页面，结果还会附带对应链接。

## 命令

### `nintendo-err`

<CommandUsage usage="nintendo-err <err_code>" :params="['err_code=报错码或结果码']" permission="public" :aliases="['nintendo_err', 'err']" />

此命令用于解析任天堂系列主机的错误代码、支持代码或结果代码。<DocHint label="支持格式" kind="rule" text="支持 3DS 与 2DS 的支持代码（形如 `002-0102`）与结果代码、Wii U 的支持代码（形如 `102-2811`）与结果代码、Switch 错误代码（形如 `2002-4153`）及十六进制值（可省略 `0x` 前缀）。\nSwitch 的 `2-BBBBB-CCCC` 应用错误代码仅识别模块与说明并跳过十六进制转换。" />成功时以嵌入卡片回复标题、补充说明与相关字段。<DocHint label="输入预处理" kind="detail" text="输入先截断至 16 个字符，不含 `0x` 前缀的有效十六进制值统一补全 `0x`。" /><DocHint label="彩蛋代码" kind="detail" text="输入 `0xdeadbeef`、`0xdeadbabe` 或 `0x8badf00d` 时跳过解析并返回固定文案。" />

示例：

<ChatExample
  :messages="[
    { role: 'user', text: '~nintendo-err 011-3021' },
    {
      role: 'bot',
      lines: [
        '011-3021 (Nintendo 2DS/3DS)',
        {
          key: 'message.colon',
          params: {
            name: { key: 'nintendo_err.message.field.category' },
            value: 'eshop (website?)',
          },
        },
        {
          key: 'message.colon',
          params: {
            name: { key: 'nintendo_err.message.field.description' },
            value: '无法在eShop找到这个应用（错误的区域或者这个东西就根本不存在）',
          },
        },
      ],
    },
    { role: 'divider', text: '无法识别' },
    { role: 'user', text: '~nintendo-err 9999-9999' },
    {
      role: 'bot',
      key: 'nintendo_err.message.invalid',
      hint: { label: '失败条件', kind: 'limit', text: '输入无法识别或不属于受支持的主机时返回此提示。' },
    },
  ]"
/>
