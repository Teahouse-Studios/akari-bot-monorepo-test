"""CLI 软件源索引的分层配置加载与全局默认文件生成。

配置按从低到高的优先级依次合并包内 ``defaults.toml``、实例 ``config/global/registry.global.toml``
与 ``registry.global.json``、旧实例 ``akaribot.toml`` 中保留的 ``[registry].sources``，
以及实例 ``config/registry.toml``。
"""

from __future__ import annotations

import json
import math
import os
import tempfile
import tomllib
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from urllib.parse import urlsplit

DEFAULTS_FILENAME = "defaults.toml"
"""CLI 包内只读默认配置文件名。"""

GLOBAL_REGISTRY_FILES = ("registry.global.toml", "registry.global.json")
"""实例全局默认层中识别的软件源配置文件名。"""

USER_REGISTRY_FILENAME = "registry.toml"
"""实例用户覆盖层中识别的软件源配置文件名。"""

ALLOWED_REGISTRY_SCHEMES = ("http", "https", "file")
"""软件源索引地址允许的 URL 协议。"""

_DEFAULTS_PATH = Path(__file__).resolve().parent / DEFAULTS_FILENAME


@dataclass(frozen=True)
class RegistryConfig:
    """合并后的软件源索引配置。

    :param sources: 索引地址列表，按尝试顺序排列。
    :param cache_ttl: 本机索引缓存的有效时长，单位为秒。
    """

    sources: tuple[str, ...]
    cache_ttl: float


@dataclass(frozen=True)
class RegistryConfigLayers:
    """软件源索引在各配置层的原始取值与合并结果。

    :param defaults: CLI 包内 ``defaults.toml`` 的默认值。
    :param global_sources: 全局默认层声明的索引地址列表，未声明时为 ``None``。
    :param global_cache_ttl: 全局默认层声明的缓存时长（秒），未声明时为 ``None``。
    :param meta_sources: 旧实例 ``akaribot.toml`` 中保留的索引地址列表，未声明时为 ``None``。
    :param user_sources: 用户覆盖层声明的索引地址列表，未声明时为 ``None``。
    :param user_cache_ttl: 用户覆盖层声明的缓存时长（秒），未声明时为 ``None``。
    :param effective: 按优先级合并后的最终配置。
    :param global_path: 全局默认配置文件路径，未提供实例目录时为 ``None``。
    :param user_path: 用户覆盖配置文件路径，未提供实例目录时为 ``None``。
    """

    defaults: RegistryConfig
    global_sources: tuple[str, ...] | None
    global_cache_ttl: float | None
    meta_sources: tuple[str, ...] | None
    user_sources: tuple[str, ...] | None
    user_cache_ttl: float | None
    effective: RegistryConfig
    global_path: Path | None
    user_path: Path | None


def defaults_path() -> Path:
    """返回 CLI 包内 ``defaults.toml`` 的路径。"""
    return _DEFAULTS_PATH


def global_registry_path(instance_root: Path) -> Path:
    """返回实例全局默认层软件源配置文件的路径。

    :param instance_root: 实例根目录。
    :return: ``config/global/registry.global.toml`` 的路径。
    """
    return Path(instance_root) / "config" / "global" / GLOBAL_REGISTRY_FILES[0]


def user_registry_path(instance_root: Path) -> Path:
    """返回实例用户覆盖层软件源配置文件的路径。

    :param instance_root: 实例根目录。
    :return: ``config/registry.toml`` 的路径。
    """
    return Path(instance_root) / "config" / USER_REGISTRY_FILENAME


def validate_registry_source(url: str) -> str:
    """校验并规范化单个软件源索引地址。

    :param url: 待校验的索引地址，支持 ``http``、``https`` 与 ``file`` 协议。
    :return: 去除首尾空白后的地址。
    :raises ValueError: 地址为空、协议不受支持，或缺少必需的主机或路径信息。
    """
    cleaned = url.strip() if isinstance(url, str) else ""
    if not cleaned:
        from akaribot.cli import i18n

        raise ValueError(i18n.t("cli.registry.error.source_empty"))
    parsed = urlsplit(cleaned)
    scheme = parsed.scheme.lower()
    if scheme not in ALLOWED_REGISTRY_SCHEMES:
        from akaribot.cli import i18n

        allowed = ", ".join(ALLOWED_REGISTRY_SCHEMES)
        raise ValueError(i18n.t("cli.registry.error.source_scheme", scheme=parsed.scheme, allowed=allowed))
    if scheme in ("http", "https") and not parsed.netloc:
        from akaribot.cli import i18n

        raise ValueError(i18n.t("cli.registry.error.source_host", url=cleaned))
    if scheme == "file" and not parsed.path:
        from akaribot.cli import i18n

        raise ValueError(i18n.t("cli.registry.error.source_path", url=cleaned))
    return cleaned


def validate_registry_ttl(value: float) -> float:
    """校验软件源索引本机缓存有效时长。

    :param value: 缓存时长，单位为秒。
    :return: 校验后的浮点秒数。
    :raises ValueError: 取值不是有限的非负数或为布尔值。
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        from akaribot.cli import i18n

        raise ValueError(i18n.t("cli.registry.error.ttl_invalid"))
    number = float(value)
    if math.isnan(number) or math.isinf(number) or number < 0:
        from akaribot.cli import i18n

        raise ValueError(i18n.t("cli.registry.error.ttl_invalid"))
    return number


def _parse_sources(raw: object) -> tuple[str, ...] | None:
    if isinstance(raw, str) or not isinstance(raw, Sequence):
        return None
    items = tuple(item.strip() for item in raw if isinstance(item, str) and item.strip())
    return items or None


def _parse_ttl(raw: object) -> float | None:
    if isinstance(raw, bool) or not isinstance(raw, (int, float)):
        return None
    value = float(raw)
    if math.isnan(value) or math.isinf(value) or value < 0:
        return None
    return value


def _read_document(path: Path) -> Mapping[str, object] | None:
    if not path.is_file():
        return None
    try:
        if path.suffix.lower() == ".json":
            data = json.loads(path.read_text(encoding="utf-8"))
        else:
            data = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, ValueError, tomllib.TOMLDecodeError):
        return None
    return data if isinstance(data, Mapping) else None


def _extract_layer(document: Mapping[str, object] | None) -> tuple[tuple[str, ...] | None, float | None]:
    if document is None:
        return None, None
    section = document.get("registry")
    if not isinstance(section, Mapping):
        return None, None
    return _parse_sources(section.get("sources")), _parse_ttl(section.get("cache_ttl"))


def _apply_layer(
    current: RegistryConfig,
    sources: tuple[str, ...] | None,
    cache_ttl: float | None,
) -> RegistryConfig:
    return RegistryConfig(
        sources=current.sources if sources is None else sources,
        cache_ttl=current.cache_ttl if cache_ttl is None else cache_ttl,
    )


@lru_cache(maxsize=1)
def load_cli_defaults() -> RegistryConfig:
    """读取并校验 CLI 包内 ``defaults.toml`` 的 ``[registry]`` 默认配置。

    :return: 包内默认软件源配置。
    :raises ValueError: 默认文件缺失、无法解析或字段取值无效。
    """
    path = defaults_path()
    try:
        document = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError) as exc:
        raise ValueError(f"{path}: {exc}") from exc
    sources, cache_ttl = _extract_layer(document)
    if sources is None:
        raise ValueError(f"{path}: [registry].sources must be a non-empty list of strings")
    if cache_ttl is None:
        raise ValueError(f"{path}: [registry].cache_ttl must be a non-negative number")
    return RegistryConfig(sources=sources, cache_ttl=cache_ttl)


def default_registry_sources() -> tuple[str, ...]:
    """返回 CLI 包内默认软件源索引地址列表。"""
    return load_cli_defaults().sources


def default_registry_source() -> str:
    """返回 CLI 包内首个默认软件源索引地址。"""
    return load_cli_defaults().sources[0]


def default_registry_cache_ttl() -> float:
    """返回 CLI 包内默认软件源索引缓存时长，单位为秒。"""
    return load_cli_defaults().cache_ttl


def inspect_registry_config(
    instance_root: Path | None = None,
    *,
    fallback_sources: Sequence[str] = (),
) -> RegistryConfigLayers:
    """采集各配置层的软件源索引取值并计算合并结果。

    :param instance_root: 实例根目录，为空时仅读取 CLI 包内默认值与兼容来源。
    :param fallback_sources: 旧实例 ``akaribot.toml`` 中保留的 ``[registry].sources``。
    :return: 包含各层原始值、文件路径与最终合并配置的对象。
    """
    defaults = load_cli_defaults()
    config = defaults
    global_sources: tuple[str, ...] | None = None
    global_cache_ttl: float | None = None
    global_path: Path | None = None
    user_path: Path | None = None
    if instance_root is not None:
        root = Path(instance_root)
        global_path = global_registry_path(root)
        user_path = user_registry_path(root)
        global_dir = root / "config" / "global"
        for filename in GLOBAL_REGISTRY_FILES:
            sources, cache_ttl = _extract_layer(_read_document(global_dir / filename))
            if sources is not None:
                global_sources = sources
            if cache_ttl is not None:
                global_cache_ttl = cache_ttl
            config = _apply_layer(config, sources, cache_ttl)
    meta_sources = _parse_sources(fallback_sources)
    if meta_sources is not None:
        config = _apply_layer(config, meta_sources, None)
    user_sources: tuple[str, ...] | None = None
    user_cache_ttl: float | None = None
    if user_path is not None:
        user_sources, user_cache_ttl = _extract_layer(_read_document(user_path))
        config = _apply_layer(config, user_sources, user_cache_ttl)
    return RegistryConfigLayers(
        defaults=defaults,
        global_sources=global_sources,
        global_cache_ttl=global_cache_ttl,
        meta_sources=meta_sources,
        user_sources=user_sources,
        user_cache_ttl=user_cache_ttl,
        effective=config,
        global_path=global_path,
        user_path=user_path,
    )


def load_registry_config(
    instance_root: Path | None = None,
    *,
    fallback_sources: Sequence[str] = (),
) -> RegistryConfig:
    """按分层优先级合并软件源索引配置。

    :param instance_root: 实例根目录，为空时仅返回 CLI 包内默认值与兼容来源。
    :param fallback_sources: 旧实例 ``akaribot.toml`` 中保留的 ``[registry].sources``。
    :return: 合并后的软件源配置。
    """
    return inspect_registry_config(instance_root, fallback_sources=fallback_sources).effective


def _write_text_atomic(target: Path, content: str) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    temp_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=target.parent,
            prefix=f".{target.name}.",
            suffix=".tmp",
            delete=False,
        ) as handle:
            temp_path = Path(handle.name)
            handle.write(content)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temp_path, target)
    finally:
        if temp_path is not None:
            temp_path.unlink(missing_ok=True)


def write_global_registry_config(instance_root: Path, *, overwrite: bool = False) -> Path:
    """以原子操作将包内 ``defaults.toml`` 写入实例 ``config/global/registry.global.toml``。

    :param instance_root: 实例根目录。
    :param overwrite: 目标文件已存在时是否覆盖。
    :return: 目标文件路径。
    """
    target = global_registry_path(instance_root)
    if target.exists() and not overwrite:
        return target
    _write_text_atomic(target, defaults_path().read_text(encoding="utf-8"))
    return target


def write_user_registry_config(
    instance_root: Path,
    *,
    sources: Sequence[str] | None = None,
    cache_ttl: float | None = None,
) -> Path:
    """校验并写入实例用户覆盖层 ``config/registry.toml`` 中的 ``[registry]`` 段。

    写入前确保全局默认文件存在，并保留目标文件中其他无关配置段与注释。

    :param instance_root: 实例根目录。
    :param sources: 待写入的索引地址列表，为 ``None`` 时保留现有值。
    :param cache_ttl: 待写入的缓存时长（秒），为 ``None`` 时保留现有值。
    :return: 目标文件路径。
    :raises ValueError: 未提供任何更新字段、地址列表为空或取值校验失败。
    """
    if sources is None and cache_ttl is None:
        raise ValueError("at least one of sources or cache_ttl must be provided")
    normalized_sources: list[str] | None = None
    if sources is not None:
        normalized_sources = []
        for raw in sources:
            cleaned = validate_registry_source(raw)
            if cleaned not in normalized_sources:
                normalized_sources.append(cleaned)
        if not normalized_sources:
            raise ValueError("registry sources must not be empty")
    validated_ttl = validate_registry_ttl(cache_ttl) if cache_ttl is not None else None

    write_global_registry_config(instance_root, overwrite=False)
    target = user_registry_path(instance_root)

    # 延迟导入 tomlkit，避免启动阶段加载 TOML 写入依赖。
    import tomlkit
    from tomlkit.exceptions import ParseError

    if target.is_file():
        try:
            doc = tomlkit.parse(target.read_text(encoding="utf-8"))
        except ParseError as exc:
            raise ValueError(f"{target}: {exc}") from exc
    else:
        doc = tomlkit.document()

    section = doc.get("registry")
    if not isinstance(section, Mapping):
        section = tomlkit.table()
        doc["registry"] = section
    if normalized_sources is not None:
        section["sources"] = normalized_sources
    if validated_ttl is not None:
        section["cache_ttl"] = validated_ttl
    _write_text_atomic(target, tomlkit.dumps(doc))
    return target


def reset_user_registry_config(
    instance_root: Path,
    *,
    reset_sources: bool = True,
    reset_ttl: bool = True,
) -> bool:
    """移除实例 ``config/registry.toml`` 中指定的软件源覆盖项。

    移除后若 ``[registry]`` 段为空则删除该段，若整个文件为空则删除该文件。

    :param instance_root: 实例根目录。
    :param reset_sources: 是否移除 ``sources`` 覆盖项。
    :param reset_ttl: 是否移除 ``cache_ttl`` 覆盖项。
    :return: 是否实际移除了至少 1 个覆盖项。
    :raises ValueError: 现有用户配置文件无法解析。
    """
    write_global_registry_config(instance_root, overwrite=False)
    target = user_registry_path(instance_root)
    if not target.is_file() or (not reset_sources and not reset_ttl):
        return False

    import tomlkit
    from tomlkit.exceptions import ParseError

    try:
        doc = tomlkit.parse(target.read_text(encoding="utf-8"))
    except ParseError as exc:
        raise ValueError(f"{target}: {exc}") from exc

    section = doc.get("registry")
    if not isinstance(section, Mapping):
        return False
    changed = False
    if reset_sources and "sources" in section:
        del section["sources"]
        changed = True
    if reset_ttl and "cache_ttl" in section:
        del section["cache_ttl"]
        changed = True
    if not changed:
        return False
    if not section:
        del doc["registry"]
    rendered = tomlkit.dumps(doc)
    if not rendered.strip():
        target.unlink(missing_ok=True)
    else:
        _write_text_atomic(target, rendered)
    return True
