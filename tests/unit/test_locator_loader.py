from pathlib import Path
from unittest.mock import Mock

import pytest

from utils.locator_loader import LocatorConfigurationError, LocatorLoader


def write_locator_file(tmp_path: Path, content: str) -> Path:
    page_file = tmp_path / "sample_page.py"
    page_file.touch()
    page_file.with_suffix(".yaml").write_text(content, encoding="utf-8")
    return page_file


def test_loads_valid_locator_schema(tmp_path: Path) -> None:
    page_file = write_locator_file(
        tmp_path,
        """
locators:
  submit_button:
    strategy: role
    role: button
    name: Submit
    exact: true
""",
    )

    loader = LocatorLoader(str(page_file))

    assert loader.path == page_file.with_suffix(".yaml")


def test_rejects_duplicate_locator_names(tmp_path: Path) -> None:
    page_file = write_locator_file(
        tmp_path,
        """
locators:
  submit_button:
    strategy: locator
    selector: button
  submit_button:
    strategy: locator
    selector: input
""",
    )

    with pytest.raises(LocatorConfigurationError, match="duplicate key"):
        LocatorLoader(str(page_file))


def test_rejects_complex_mapping_keys_with_configuration_error(
    tmp_path: Path,
) -> None:
    page_file = write_locator_file(
        tmp_path,
        """
locators:
  ? [complex, key]
  :
    strategy: locator
    selector: button
""",
    )

    with pytest.raises(
        LocatorConfigurationError,
        match="mapping keys must be strings, found list",
    ):
        LocatorLoader(str(page_file))


def test_rejects_mixed_type_unknown_keys_with_configuration_error(
    tmp_path: Path,
) -> None:
    page_file = write_locator_file(
        tmp_path,
        """
locators:
  submit_button:
    strategy: locator
    selector: button
    script: ignored
    true: ignored
""",
    )

    with pytest.raises(
        LocatorConfigurationError,
        match="mapping keys must be strings, found bool",
    ):
        LocatorLoader(str(page_file))


def test_rejects_unknown_locator_fields(tmp_path: Path) -> None:
    page_file = write_locator_file(
        tmp_path,
        """
locators:
  submit_button:
    strategy: locator
    selector: button
    script: alert('not allowed')
""",
    )

    with pytest.raises(LocatorConfigurationError, match="unknown fields"):
        LocatorLoader(str(page_file))


def test_rejects_explicit_null_role_name(tmp_path: Path) -> None:
    page_file = write_locator_file(
        tmp_path,
        """
locators:
  submit_button:
    strategy: role
    role: button
    name: null
""",
    )

    with pytest.raises(
        LocatorConfigurationError,
        match="requires string 'name'",
    ):
        LocatorLoader(str(page_file))


def test_allows_omitted_role_name(tmp_path: Path) -> None:
    page_file = write_locator_file(
        tmp_path,
        """
locators:
  any_button:
    strategy: role
    role: button
""",
    )
    root = Mock()
    expected_locator = object()
    root.get_by_role.return_value = expected_locator

    locator = LocatorLoader(str(page_file)).get(root, "any_button")

    assert locator is expected_locator
    root.get_by_role.assert_called_once_with("button", name=None, exact=False)


def test_sexagesimal_value_is_not_constructed_as_an_integer(tmp_path: Path) -> None:
    page_file = write_locator_file(
        tmp_path,
        """
locators:
  unusual_selector:
    strategy: locator
    selector: 1:2:3
""",
    )
    root = Mock()
    expected_locator = object()
    root.locator.return_value = expected_locator

    locator = LocatorLoader(str(page_file)).get(root, "unusual_selector")

    assert locator is expected_locator
    root.locator.assert_called_once_with("1:2:3")


@pytest.mark.parametrize("yaml_feature", ["&shared", "*shared", "!!str"])
def test_rejects_yaml_anchors_aliases_and_tags(
    tmp_path: Path,
    yaml_feature: str,
) -> None:
    page_file = write_locator_file(
        tmp_path,
        f"""
locators:
  submit_button:
    strategy: locator
    selector: {yaml_feature} button
""",
    )

    with pytest.raises(
        LocatorConfigurationError,
        match="cannot use YAML aliases, anchors, or tags",
    ):
        LocatorLoader(str(page_file))
