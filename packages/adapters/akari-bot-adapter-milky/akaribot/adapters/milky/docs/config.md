# Milky 配置项

本文整理了 Milky 适配器的配置项与填写注意事项。

## 公开配置

<ModuleConfigFields table="bot_milky" instance="milky" />

## 密钥配置

<ModuleConfigFields table="bot_milky_secret" />

## 说明

- 适配器会自动移除 `qq_host` 末尾的斜杠，并在未填写协议前缀时补全 `http://`。
<!-- @include: @/_snippets/qq-reaction-emoji.md -->
