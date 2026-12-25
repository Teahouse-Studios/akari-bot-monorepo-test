"""tools/build_registry.py 的元数据提取与工作区自检测试。"""

import importlib.util
import sys
from pathlib import Path

from akaribot.testing import Tester, func_case

REPO_ROOT = Path(__file__).resolve().parents[2]
TOOL_PATH = REPO_ROOT / "tools" / "build_registry.py"


def _load_tool():
    spec = importlib.util.spec_from_file_location("build_registry_under_test", TOOL_PATH)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


tool = _load_tool()


def _test_project_authors_and_homepage_fallback():
    project = {
        "authors": [{"name": "Alice"}, {"name": "Alice"}, {"name": " Bob "}],
        "urls": {"Documentation": "https://example.com/docs", "Source": "https://example.com/repo"},
    }
    authors = tool.project_authors(project)
    homepage = tool.project_homepage(project)
    explicit_home = tool.project_homepage({**project, "urls": {**project["urls"], "Homepage": "https://example.com"}})
    base_package = tool.Package(
        kind="module",
        name="demo",
        dist="akari-bot-module-demo",
        version="0.1.0",
        description="示例模块。",
        import_path="akaribot.modules.demo",
        path="packages/modules/akari-bot-module-demo/pyproject.toml",
        root=REPO_ROOT,
        manifest={"provides_modules": ["demo"]},
        authors=authors,
        homepage=homepage,
    )
    override_package = tool.Package(
        **{
            **base_package.__dict__,
            "manifest": {"provides_modules": ["demo"], "authors": ["ManifestAuthor"], "homepage": "https://override"},
        }
    )
    default_entry = tool.build_entry(base_package, {})
    override_entry = tool.build_entry(override_package, {})
    return (
        authors == ("Alice", "Bob")
        and homepage == "https://example.com/repo"
        and explicit_home == "https://example.com"
        and default_entry["authors"] == ["Alice", "Bob"]
        and default_entry["homepage"] == "https://example.com/repo"
        and override_entry["authors"] == ["ManifestAuthor"]
        and override_entry["homepage"] == "https://override"
    )


def _test_workspace_registry_checks_and_metadata():
    packages, _ = tool.discover_packages()
    registry = tool.build_registry(packages, {}, "2026-12-25T00:00:00Z")
    problems = tool.self_check(registry) + tool.check_manifest_sources(packages)
    ai = next((item for item in registry["modules"] if item["dist"] == "akari-bot-module-ai"), None)
    return not problems and ai is not None and len(ai["authors"]) >= 2 and bool(ai["homepage"])


@func_case
async def test_build_registry(tester: Tester):
    """tools.build_registry 元数据读取与工作区自检测试。"""
    await tester.test(_test_project_authors_and_homepage_fallback, "读取 pyproject 作者与主页并支持 manifest 覆盖")
    await tester.test(_test_workspace_registry_checks_and_metadata, "工作区生成结果通过自检且包含作者与主页")
    return tester
