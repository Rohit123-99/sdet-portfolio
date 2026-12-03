import hashlib
from collections.abc import Generator
from pathlib import Path
from typing import Any

import allure
import pytest
from allure_commons.types import AttachmentType
from slugify import slugify


_ATTACHMENT_DETAILS = {
    ".png": ("screenshot", AttachmentType.PNG, None),
    ".webm": ("video", "video/webm", "webm"),
    ".zip": ("trace", "application/zip", "zip"),
}


def pytest_addoption(parser: pytest.Parser) -> None:
    group = parser.getgroup("portfolio reporting")
    group.addoption(
        "--run-artifact-demo",
        action="store_true",
        default=False,
        help="Run opt-in tests that fail intentionally to verify artifacts.",
    )


def pytest_collection_modifyitems(
    config: pytest.Config,
    items: list[pytest.Item],
) -> None:
    if config.getoption("--run-artifact-demo"):
        return

    demo_items = [item for item in items if item.get_closest_marker("artifact_demo")]
    if not demo_items:
        return

    items[:] = [item for item in items if item not in demo_items]
    config.hook.pytest_deselected(items=demo_items)


def _truncate_name(name: str) -> str:
    if len(name) < 256:
        return name
    digest = hashlib.sha256(name.encode()).hexdigest()[:7]
    return f"{name[:100]}-{digest}-{name[-100:]}"


def _artifact_directory(item: pytest.Item) -> Path:
    output_directory = Path(item.config.getoption("--output"))
    return output_directory / _truncate_name(slugify(item.nodeid))


def _allure_is_enabled(config: pytest.Config) -> bool:
    return bool(getattr(config.option, "allure_report_dir", None))


@pytest.hookimpl(hookwrapper=True, trylast=True)
def pytest_runtest_makereport(
    item: pytest.Item,
    call: pytest.CallInfo[Any],
) -> Generator[None, Any, None]:
    outcome = yield
    report = outcome.get_result()
    if report.when != "teardown" or not _allure_is_enabled(item.config):
        return

    artifact_directory = _artifact_directory(item)
    if not artifact_directory.is_dir():
        return

    for artifact_path in sorted(artifact_directory.iterdir()):
        attachment_details = _ATTACHMENT_DETAILS.get(artifact_path.suffix.lower())
        if attachment_details is None or not artifact_path.is_file():
            continue

        label, attachment_type, extension = attachment_details
        allure.attach.file(
            str(artifact_path),
            name=f"Playwright {label}: {artifact_path.name}",
            attachment_type=attachment_type,
            extension=extension,
        )
