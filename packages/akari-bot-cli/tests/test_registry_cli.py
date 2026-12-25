"""软件源索引配置层、CLI 子命令与 init --registry 选项测试。"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import mock

from typer.testing import CliRunner

from akaribot.cli import i18n, main
from akaribot.cli.instance import InstanceMeta
from akaribot.cli.registry_config import (
    default_registry_cache_ttl,
    default_registry_source,
    global_registry_path,
    inspect_registry_config,
    reset_user_registry_config,
    user_registry_path,
    validate_registry_source,
    validate_registry_ttl,
    write_global_registry_config,
    write_user_registry_config,
)
from akaribot.cli.venv import RegistryCatalog
from akaribot.testing import Tester, func_case


def _use_cli_locale() -> None:
    i18n.build_locale_snapshot(list(i18n.SUPPORTED_LOCALES), [i18n.locales_dir()], "akaribot-cli")
    i18n.connect_locale_snapshot("akaribot-cli")


def _run(*args: str):
    return CliRunner().invoke(main.app, list(args))


def _make_instance(root: Path, *, legacy_sources: list[str] | None = None) -> None:
    (root / "config").mkdir(parents=True, exist_ok=True)
    meta = InstanceMeta.create(root, locale="zh_cn", mode="installed", registry_sources=legacy_sources)
    meta.save()
    write_global_registry_config(root, overwrite=True)


def _raises_value_error(fn, *args) -> bool:
    try:
        fn(*args)
    except ValueError:
        return True
    return False


async def _test_validators():
    valid_http = validate_registry_source("  https://mirror.example.com/registry.json  ")
    valid_file = validate_registry_source("file:///tmp/registry.json")
    bad_urls = (
        "",
        "   ",
        "ftp://mirror.example.com/registry.json",
        "https://",
        "file://",
        "mirror.example.com/registry.json",
    )
    bad_ttls = (True, False, "10", -1, float("nan"), float("inf"), float("-inf"))
    return (
        valid_http == "https://mirror.example.com/registry.json"
        and valid_file == "file:///tmp/registry.json"
        and all(_raises_value_error(validate_registry_source, item) for item in bad_urls)
        and validate_registry_ttl(0) == 0.0
        and validate_registry_ttl(120) == 120.0
        and all(_raises_value_error(validate_registry_ttl, item) for item in bad_ttls)
    )


async def _test_registry_show_set_and_layers():
    with TemporaryDirectory(prefix="akari-reg-cli-") as raw:
        root = Path(raw).resolve()
        _make_instance(root, legacy_sources=["https://legacy.example.com/registry.json"])

        initial_res = _run("registry", "show", "-I", str(root), "--json")
        initial = json.loads(initial_res.stdout)
        plain_res = _run("registry", "show", "-I", str(root))

        set_res = _run(
            "registry",
            "set",
            "-I",
            str(root),
            "-s",
            "https://a.example.com/registry.json,https://b.example.com/registry.json",
            "--ttl",
            "90",
            "--json",
        )
        updated = json.loads(set_res.stdout)
        after = inspect_registry_config(root)

        bad_missing = _run("registry", "set", "-I", str(root))
        bad_url = _run("registry", "set", "-I", str(root), "-s", "ftp://bad.example.com/r.json")
        bad_ttl = _run("registry", "set", "-I", str(root), "--ttl", "-5")
        return (
            initial_res.exit_code == 0
            and initial["sources"] == ["https://legacy.example.com/registry.json"]
            and initial["overrides"]["sources"] == "meta"
            and initial["overrides"]["cache_ttl"] == "global"
            and initial["global_path"] == str(global_registry_path(root))
            and initial["user_path"] == str(user_registry_path(root))
            and plain_res.exit_code == 0
            and "legacy.example.com" in plain_res.stdout
            and set_res.exit_code == 0
            and updated["changed"] is True
            and updated["sources"] == ["https://a.example.com/registry.json", "https://b.example.com/registry.json"]
            and updated["cache_ttl"] == 90.0
            and updated["overrides"] == {"sources": "user", "cache_ttl": "user"}
            and after.effective.sources
            == (
                "https://a.example.com/registry.json",
                "https://b.example.com/registry.json",
            )
            and bad_missing.exit_code != 0
            and bad_url.exit_code != 0
            and bad_ttl.exit_code != 0
        )


async def _test_registry_add_remove_and_reset():
    with TemporaryDirectory(prefix="akari-reg-ops-") as raw:
        root = Path(raw).resolve()
        _make_instance(root)
        default_url = default_registry_source()
        default_ttl = default_registry_cache_ttl()
        mirror = "https://mirror.example.com/registry.json"

        add_res = _run("registry", "add", mirror, "-I", str(root), "--json")
        add_data = json.loads(add_res.stdout)
        dup_res = _run("registry", "add", mirror, "-I", str(root), "--json")
        dup_data = json.loads(dup_res.stdout)
        first_res = _run("registry", "add", mirror, "--first", "-I", str(root), "--json")
        first_data = json.loads(first_res.stdout)

        rm_res = _run("registry", "remove", default_url, "-I", str(root), "--json")
        rm_data = json.loads(rm_res.stdout)
        rm_last = _run("registry", "remove", mirror, "-I", str(root))
        rm_missing = _run("registry", "remove", "https://missing.example.com/r.json", "-I", str(root))

        _run("registry", "set", "--ttl", "12", "-I", str(root))
        reset_sources_res = _run("registry", "reset", "--sources", "-I", str(root), "--json")
        reset_sources = json.loads(reset_sources_res.stdout)
        still_exists_after_partial = user_registry_path(root).is_file()

        reset_ttl_res = _run("registry", "reset", "--ttl", "-I", str(root), "--json")
        reset_ttl = json.loads(reset_ttl_res.stdout)
        removed_when_empty = not user_registry_path(root).exists()

        reset_noop = _run("registry", "reset", "-I", str(root), "--json")
        reset_noop_data = json.loads(reset_noop.stdout)
        return (
            add_res.exit_code == 0
            and add_data["changed"] is True
            and add_data["sources"] == [default_url, mirror]
            and dup_res.exit_code == 0
            and dup_data["changed"] is False
            and first_res.exit_code == 0
            and first_data["changed"] is True
            and first_data["sources"] == [mirror, default_url]
            and rm_res.exit_code == 0
            and rm_data["sources"] == [mirror]
            and rm_last.exit_code != 0
            and rm_missing.exit_code != 0
            and reset_sources_res.exit_code == 0
            and reset_sources["changed"] is True
            and reset_sources["sources"] == [default_url]
            and reset_sources["cache_ttl"] == 12.0
            and still_exists_after_partial
            and reset_ttl_res.exit_code == 0
            and reset_ttl["changed"] is True
            and reset_ttl["cache_ttl"] == default_ttl
            and removed_when_empty
            and reset_noop.exit_code == 0
            and reset_noop_data["changed"] is False
        )


async def _test_user_registry_preserves_other_sections():
    with TemporaryDirectory(prefix="akari-reg-keep-") as raw:
        root = Path(raw).resolve()
        user_path = user_registry_path(root)
        user_path.parent.mkdir(parents=True, exist_ok=True)
        user_path.write_text("[custom]\nflag = true\n", encoding="utf-8")

        write_user_registry_config(root, sources=["https://mirror.example.com/registry.json"], cache_ttl=30)
        written = user_path.read_text(encoding="utf-8")
        changed = reset_user_registry_config(root, reset_sources=True, reset_ttl=True)
        after = user_path.read_text(encoding="utf-8")
        return (
            changed is True
            and "[custom]" in written
            and "flag = true" in written
            and "mirror.example.com" in written
            and "[custom]" in after
            and "flag = true" in after
            and "[registry]" not in after
        )


async def _test_init_registry_option():
    with TemporaryDirectory(prefix="akari-init-reg-") as raw:
        base = Path(raw).resolve()
        dry_root = base / "dry"
        real_root = base / "real"
        bad_root = base / "bad"
        custom_url = "https://mirror.example.com/registry.json"
        seen_sources: list[tuple[str, ...]] = []

        def _fake_load(sources, **kwargs):
            seen_sources.append(tuple(sources))
            return RegistryCatalog.from_payload(
                {
                    "core": {"name": "core", "dist": "akari-bot-core", "latest": "0.3.3"},
                    "adapters": [{"name": "telegram", "dist": "akari-bot-adapter-telegram", "latest": "0.1.0"}],
                }
            )

        fake_proc = subprocess.CompletedProcess([], 0, stdout="1\n", stderr="")
        with (
            mock.patch("akaribot.cli.venv.RegistryCatalog.load", side_effect=_fake_load),
            mock.patch("akaribot.cli.venv.CommandRunner.run_checked", return_value=None),
            mock.patch("akaribot.cli.venv.CommandRunner.run", return_value=None),
            mock.patch("akaribot.cli.venv.config_sync_many", return_value=None),
            mock.patch("akaribot.cli.venv.db_upgrade", return_value=None),
            mock.patch("akaribot.cli.instance.Instance.run_python_capture", return_value=fake_proc),
            mock.patch("akaribot.cli.commands.init.InstanceRegistry"),
        ):
            dry_res = _run(
                "init",
                str(dry_root),
                "--non-interactive",
                "--no-venv",
                "--dry-run",
                "--registry",
                custom_url,
            )
            real_res = _run(
                "init",
                str(real_root),
                "--non-interactive",
                "--no-venv",
                "--registry",
                custom_url,
            )
            bad_res = _run(
                "init",
                str(bad_root),
                "--non-interactive",
                "--no-venv",
                "--registry",
                "ftp://bad.example.com/registry.json",
            )

        loaded = inspect_registry_config(real_root)
        return (
            dry_res.exit_code == 0
            and not user_registry_path(dry_root).exists()
            and real_res.exit_code == 0
            and global_registry_path(real_root).is_file()
            and user_registry_path(real_root).is_file()
            and loaded.user_sources == (custom_url,)
            and seen_sources == [(custom_url,), (custom_url,)]
            and bad_res.exit_code != 0
        )


@func_case
async def test_registry_cli(tester: Tester):
    """cli.registry 软件源索引配置命令与 init --registry 选项测试"""
    _use_cli_locale()
    await tester.test(_test_validators, "索引地址与缓存时长校验规则生效")
    await tester.test(_test_registry_show_set_and_layers, "registry show 与 set 正确读写并显示生效层级")
    await tester.test(_test_registry_add_remove_and_reset, "registry add、remove 与 reset 按预期更新与清理覆盖层")
    await tester.test(_test_user_registry_preserves_other_sections, "覆盖与重置操作保留其他无关配置段")
    await tester.test(_test_init_registry_option, "init --registry 支持试运行、写入覆盖层并拒绝无效地址")
    return tester
