# Web 控制台适配器

Web 控制台适配器会在实例内启动一套 Web 服务，提供浏览器控制台与内置 API，方便直接管理机器人。

## 平台概述

服务基于 FastAPI 与 uvicorn。前端静态资源优先读取实例的 `data/webui/dist` 目录，该目录不存在时使用 `akari-bot-webui` 包。

控制台通过会话连接机器人，支持发送消息、管理会话与文件，也可以查阅配置、日志与统计数据。

适配器默认启用，使用实例内服务，无需平台账号。访问、认证与反向代理的完整说明参见 [WebUI 控制台](webui.md)。

## 安装

在实例目录中执行：

```sh
akaribot module add akari-bot-adapter-web
```

`bot_web.enable` 默认为 `true`，安装后随实例启动。

## 配置

完整配置字段与默认值参见[配置项](config.md)。 <DocHint label="文件位置" kind="detail" text="默认值保存在 `config/global/bot_web.global.toml`。\n修改配置或填写密钥请编辑 `config/bot_web.toml`。" /> <DocHint label="多实例" kind="tip" text="需要多个实例时，执行 `akaribot adapter instance add web <实例 ID>`，会生成独立配置文件 `config/bot_web-<实例 ID>.toml`。" />

## 服务监听

- 默认监听 `127.0.0.1:6485`，WebUI 地址为 `http://127.0.0.1:6485/webui`。 <DocHint label="端口分配" kind="detail" text="端口占用时自动顺延尝试，设为 `0` 时禁用服务。" /> <DocHint label="HTTPS 协议" kind="detail" text="`enable_https` 仅切换协议标识，TLS 加密由反向代理处理。" />

## 认证

- 未设置密码时，登录接口直接返回令牌。初次访问后应立即设置密码。
- 认证支持 Argon2 密码哈希、基于时间的一次性密码（TOTP）两步验证与恢复代码。 <DocHint label="令牌规则" kind="rule" text="令牌有效期为 24 小时，修改密码后旧令牌失效。\n`jwt_secret` 为空时，适配器在首次启动期间会自动生成密钥并写回配置文件。" /> <DocHint label="失败封禁" kind="rule" text="`login_max_attempt` 控制 10 分钟内的登录失败次数上限，超过上限后服务会将来源 IP 封禁 1 小时。" />
- `allow_origins` 控制跨源资源共享（CORS）来源。`forwarded_allow_ips` 指定可信反向代理地址。

## 包管理

内置 API 提供模块包与适配器包的管理接口，覆盖 `akaribot module` 的主要功能。接口范围参见 [WebUI 控制台](webui.md)。

接口的主要行为如下：

- 读取接口返回 `akaribot` 命令的 `--json` 输出。
- 写入接口交由 `akaribot` 子进程执行。
- 安装、卸载与更新以事件流返回进度。

## 适配器管理

内置 API 提供适配器实例的管理接口，覆盖 `akaribot adapter` 与 `akaribot config set` 的主要功能。

- 适配器的 `enable` 与配置项修改后，需要重启实例才能生效。

## 平台能力

<AdapterCapabilities
  adapter="web"
  :notes="{
    audio: { label: '仅出站', kind: 'limit', text: '出站支持发送图片、音频与视频，入站支持文本与图片。' },
    video: { label: '仅出站', kind: 'limit', text: '出站支持发送图片、音频与视频，入站支持文本与图片。' },
    markdown_toggle: { label: '界面切换', kind: 'detail', text: '可以在控制台界面中切换是否渲染 Markdown。' },
    require_enable_modules: { label: '始终可用', kind: 'detail', text: '控制台始终可用，无需按会话启用模块。' },
  }"
/>

## 会话规则

- 目标固定为 `Web|Console|0`，发送者固定为 `Web|0`，按私聊会话处理。 <DocHint label="权限" kind="detail" text="`Web|0` 在服务启动时自动获得超级用户身份，所有控制台消息进入同一会话。" />

## 外部依赖

- `akari-bot-webui` 提供 WebUI 静态资源。实例中存在 `data/webui/dist` 时优先使用该目录。
- uvicorn 提供 HTTP 服务。公网部署时由反向代理处理 HTTPS/TLS 加密。
