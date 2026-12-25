"""管理实例软件源索引配置。

配置文件按从低到高的优先级分层合并。该命令组仅写入实例用户覆盖层
``config/registry.toml``，保留包内 ``defaults.toml`` 与 ``config/global/registry.global.toml``。
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Annotated, Any

import typer
from rich.table import Table

from akaribot.cli import i18n
from akaribot.cli.instance import Instance, split_names
from akaribot.cli.registry_config import (
    RegistryConfigLayers,
    inspect_registry_config,
    reset_user_registry_config,
    validate_registry_source,
    validate_registry_ttl,
    write_user_registry_config,
)
from akaribot.cli.ui import InstancePathOption, console, emit_json, fail, ok, require_instance, warn

app = typer.Typer(help=i18n.t("cli.registry.help"), no_args_is_help=True)

JsonOption = Annotated[bool, typer.Option("--json", help=i18n.t("cli.common.json_option"))]


def _fallback_sources(target: Instance) -> tuple[str, ...]:
    section = target.meta.doc.get("registry")
    if not isinstance(section, Mapping):
        return ()
    raw = section.get("sources")
    if isinstance(raw, (list, tuple)):
        return tuple(str(item) for item in raw if isinstance(item, str))
    return ()


def _inspect(target: Instance) -> RegistryConfigLayers:
    return inspect_registry_config(target.root, fallback_sources=_fallback_sources(target))


def _origin_name(layers: RegistryConfigLayers, field: str) -> str:
    if field == "sources":
        if layers.user_sources is not None:
            return "user"
        if layers.meta_sources is not None:
            return "meta"
        if layers.global_sources is not None:
            return "global"
        return "defaults"
    if layers.user_cache_ttl is not None:
        return "user"
    if layers.global_cache_ttl is not None:
        return "global"
    return "defaults"


def _origin_label(origin: str) -> str:
    return i18n.t(f"cli.registry.origin.{origin}")


def _format_ttl(value: float) -> str:
    return f"{value:g} s"


def _payload(target: Instance, layers: RegistryConfigLayers, **extra: Any) -> dict[str, Any]:
    return {
        "instance": str(target.root),
        "sources": list(layers.effective.sources),
        "cache_ttl": layers.effective.cache_ttl,
        "global_path": str(layers.global_path) if layers.global_path is not None else None,
        "user_path": str(layers.user_path) if layers.user_path is not None else None,
        "overrides": {
            "sources": _origin_name(layers, "sources"),
            "cache_ttl": _origin_name(layers, "cache_ttl"),
        },
        "layers": {
            "defaults": {
                "sources": list(layers.defaults.sources),
                "cache_ttl": layers.defaults.cache_ttl,
            },
            "global": {
                "sources": list(layers.global_sources) if layers.global_sources is not None else None,
                "cache_ttl": layers.global_cache_ttl,
            },
            "meta": {
                "sources": list(layers.meta_sources) if layers.meta_sources is not None else None,
            },
            "user": {
                "sources": list(layers.user_sources) if layers.user_sources is not None else None,
                "cache_ttl": layers.user_cache_ttl,
            },
        },
        **extra,
    }


def _print_summary(target: Instance, layers: RegistryConfigLayers) -> None:
    sep = i18n.t("cli.common.list_separator")
    table = Table(title=i18n.t("cli.registry.show.title"), show_header=False, padding=(0, 2))
    table.add_row(i18n.t("cli.registry.show.instance"), str(target.root))
    table.add_row(
        i18n.t("cli.registry.show.sources"),
        sep.join(layers.effective.sources),
    )
    table.add_row(
        i18n.t("cli.registry.show.sources_origin"),
        _origin_label(_origin_name(layers, "sources")),
    )
    table.add_row(
        i18n.t("cli.registry.show.cache_ttl"),
        _format_ttl(layers.effective.cache_ttl),
    )
    table.add_row(
        i18n.t("cli.registry.show.cache_ttl_origin"),
        _origin_label(_origin_name(layers, "cache_ttl")),
    )
    table.add_row(
        i18n.t("cli.registry.show.global_path"),
        str(layers.global_path) if layers.global_path is not None else "-",
    )
    table.add_row(
        i18n.t("cli.registry.show.user_path"),
        str(layers.user_path) if layers.user_path is not None else "-",
    )
    console.print(table)


@app.command("show", help=i18n.t("cli.registry.show.help"))
def show(
    instance: InstancePathOption = None,
    as_json: JsonOption = False,
) -> None:
    """显示当前实例合并后的软件源索引配置、生效层级与配置文件路径。"""
    target = require_instance(instance)
    layers = _inspect(target)
    if as_json:
        emit_json(_payload(target, layers))
        return
    _print_summary(target, layers)


@app.command("set", help=i18n.t("cli.registry.set.help"))
def set_config(
    source: Annotated[
        list[str] | None,
        typer.Option("--source", "-s", help=i18n.t("cli.registry.option.source")),
    ] = None,
    ttl: Annotated[
        float | None,
        typer.Option("--ttl", help=i18n.t("cli.registry.option.ttl")),
    ] = None,
    instance: InstancePathOption = None,
    as_json: JsonOption = False,
) -> None:
    """设置实例软件源索引地址列表或本机缓存时长。"""
    target = require_instance(instance)
    sources = split_names(source) if source is not None else None
    if sources is None and ttl is None:
        fail(i18n.t("cli.registry.error.missing_fields"))
    if sources is not None and not sources:
        fail(i18n.t("cli.registry.error.empty_sources"))
    try:
        validated_sources = [validate_registry_source(item) for item in sources] if sources is not None else None
        validated_ttl = validate_registry_ttl(ttl) if ttl is not None else None
        write_user_registry_config(target.root, sources=validated_sources, cache_ttl=validated_ttl)
    except ValueError as exc:
        fail(str(exc))
    except OSError as exc:
        fail(i18n.t("cli.registry.error.write_failed", error=exc))
    layers = _inspect(target)
    if as_json:
        emit_json(_payload(target, layers, changed=True))
        return
    ok(i18n.t("cli.registry.set.updated", path=layers.user_path))


@app.command("add", help=i18n.t("cli.registry.add.help"))
def add_source(
    url: Annotated[str, typer.Argument(help=i18n.t("cli.registry.arg.url"))],
    first: Annotated[bool, typer.Option("--first", help=i18n.t("cli.registry.option.first"))] = False,
    instance: InstancePathOption = None,
    as_json: JsonOption = False,
) -> None:
    """向实例软件源索引列表追加或前置一个地址。"""
    target = require_instance(instance)
    try:
        cleaned = validate_registry_source(url)
    except ValueError as exc:
        fail(str(exc))
    layers = _inspect(target)
    current = list(layers.effective.sources)
    if first:
        updated = [cleaned, *(item for item in current if item != cleaned)]
    elif cleaned in current:
        if as_json:
            emit_json(_payload(target, layers, changed=False))
            return
        warn(i18n.t("cli.registry.add.exists", url=cleaned))
        return
    else:
        updated = [*current, cleaned]
    changed = updated != current
    if changed:
        try:
            write_user_registry_config(target.root, sources=updated)
        except (ValueError, OSError) as exc:
            fail(i18n.t("cli.registry.error.write_failed", error=exc))
        layers = _inspect(target)
    if as_json:
        emit_json(_payload(target, layers, changed=changed))
        return
    if changed:
        ok(i18n.t("cli.registry.add.added", url=cleaned))
    else:
        console.print(i18n.t("cli.registry.add.already_first", url=cleaned))


@app.command("remove", help=i18n.t("cli.registry.remove.help"))
def remove_source(
    url: Annotated[str, typer.Argument(help=i18n.t("cli.registry.arg.url"))],
    instance: InstancePathOption = None,
    as_json: JsonOption = False,
) -> None:
    """从实例软件源索引列表中移除指定地址。"""
    target = require_instance(instance)
    cleaned = url.strip()
    layers = _inspect(target)
    current = list(layers.effective.sources)
    if cleaned not in current:
        fail(i18n.t("cli.registry.remove.not_found", url=cleaned))
    remaining = [item for item in current if item != cleaned]
    if not remaining:
        fail(i18n.t("cli.registry.remove.last_source"))
    try:
        write_user_registry_config(target.root, sources=remaining)
    except (ValueError, OSError) as exc:
        fail(i18n.t("cli.registry.error.write_failed", error=exc))
    layers = _inspect(target)
    if as_json:
        emit_json(_payload(target, layers, changed=True))
        return
    ok(i18n.t("cli.registry.remove.removed", url=cleaned))


@app.command("reset", help=i18n.t("cli.registry.reset.help"))
def reset_config(
    sources: Annotated[bool, typer.Option("--sources", help=i18n.t("cli.registry.option.reset_sources"))] = False,
    ttl: Annotated[bool, typer.Option("--ttl", help=i18n.t("cli.registry.option.reset_ttl"))] = False,
    instance: InstancePathOption = None,
    as_json: JsonOption = False,
) -> None:
    """清除用户覆盖层中的软件源配置并恢复下层默认值。"""
    target = require_instance(instance)
    reset_all = not sources and not ttl
    try:
        changed = reset_user_registry_config(
            target.root,
            reset_sources=True if reset_all else sources,
            reset_ttl=True if reset_all else ttl,
        )
    except (ValueError, OSError) as exc:
        fail(i18n.t("cli.registry.error.write_failed", error=exc))
    layers = _inspect(target)
    if as_json:
        emit_json(_payload(target, layers, changed=changed))
        return
    if changed:
        ok(i18n.t("cli.registry.reset.done"))
    else:
        console.print(i18n.t("cli.registry.reset.unchanged"))
