from pathlib import Path
from typing import Any

import yaml
from playwright.sync_api import Locator, Page
from yaml.constructor import ConstructorError
from yaml.nodes import MappingNode
from yaml.tokens import AliasToken, AnchorToken, TagToken


LocatorRoot = Page | Locator
_MAX_CONFIG_BYTES = 64 * 1024
_YAML_INTEGER_TAG = "tag:yaml.org,2002:int"
_REQUIRED_FIELDS = {
    "locator": frozenset({"strategy", "selector"}),
    "placeholder": frozenset({"strategy", "text"}),
    "role": frozenset({"strategy", "role"}),
}
_OPTIONAL_FIELDS = {
    "locator": frozenset(),
    "placeholder": frozenset({"exact"}),
    "role": frozenset({"name", "exact"}),
}


class _UniqueKeySafeLoader(yaml.SafeLoader):
    """Safe YAML loader that also rejects duplicate mapping keys."""

    def construct_mapping(
        self,
        node: MappingNode,
        deep: bool = False,
    ) -> dict[Any, Any]:
        mapping: dict[Any, Any] = {}
        for key_node, value_node in node.value:
            key = self.construct_object(key_node, deep=deep)
            if not isinstance(key, str):
                raise ConstructorError(
                    "while constructing a mapping",
                    node.start_mark,
                    f"mapping keys must be strings, found {type(key).__name__}",
                    key_node.start_mark,
                )
            if key in mapping:
                raise ConstructorError(
                    "while constructing a mapping",
                    node.start_mark,
                    f"found duplicate key {key!r}",
                    key_node.start_mark,
                )
            mapping[key] = self.construct_object(value_node, deep=deep)
        return mapping


# Locator definitions need strings and booleans, never integers. Removing this
# resolver also avoids PyYAML's vulnerable sexagesimal-integer construction path.
_UniqueKeySafeLoader.yaml_implicit_resolvers = {
    leading_character: [
        (tag, pattern) for tag, pattern in resolvers if tag != _YAML_INTEGER_TAG
    ]
    for leading_character, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
}


class LocatorConfigurationError(ValueError):
    """Raised when a page locator YAML file is missing or invalid."""


class LocatorLoader:
    """Load and build Playwright locators from a page's adjacent YAML file."""

    def __init__(self, page_file: str) -> None:
        self.path = Path(page_file).with_suffix(".yaml")
        self._definitions = self._load_definitions()

    def get(self, root: LocatorRoot, name: str) -> Locator:
        """Build one named locator relative to a Page or another Locator."""
        try:
            definition = self._definitions[name]
        except KeyError as error:
            raise LocatorConfigurationError(
                f"Locator {name!r} is not defined in {self.path}"
            ) from error

        strategy = self._required_string(definition, "strategy", name)
        exact = definition.get("exact", False)
        if not isinstance(exact, bool):
            raise LocatorConfigurationError(
                f"Locator {name!r} in {self.path} must use a boolean 'exact' value"
            )

        if strategy == "locator":
            selector = self._required_string(definition, "selector", name)
            return root.locator(selector)

        if strategy == "placeholder":
            text = self._required_string(definition, "text", name)
            return root.get_by_placeholder(text, exact=exact)

        if strategy == "role":
            role = self._required_string(definition, "role", name)
            accessible_name = definition.get("name")
            if accessible_name is not None and not isinstance(accessible_name, str):
                raise LocatorConfigurationError(
                    f"Locator {name!r} in {self.path} must use a string 'name' value"
                )
            return root.get_by_role(role, name=accessible_name, exact=exact)

        raise LocatorConfigurationError(
            f"Locator {name!r} in {self.path} uses unsupported strategy {strategy!r}"
        )

    def _load_definitions(self) -> dict[str, dict[str, Any]]:
        if not self.path.is_file():
            raise LocatorConfigurationError(
                f"Locator configuration file does not exist: {self.path}"
            )

        if self.path.stat().st_size > _MAX_CONFIG_BYTES:
            raise LocatorConfigurationError(
                f"Locator configuration exceeds {_MAX_CONFIG_BYTES} bytes: {self.path}"
            )

        source = self.path.read_text(encoding="utf-8")
        try:
            for token in yaml.scan(source):
                if isinstance(token, (AliasToken, AnchorToken, TagToken)):
                    raise LocatorConfigurationError(
                        f"Locator configuration cannot use YAML aliases, anchors, or tags: "
                        f"{self.path}"
                    )
            document = yaml.load(source, Loader=_UniqueKeySafeLoader)
        except yaml.YAMLError as error:
            raise LocatorConfigurationError(
                f"Invalid YAML in locator configuration {self.path}: {error.problem}"
            ) from error

        if not isinstance(document, dict):
            raise LocatorConfigurationError(
                f"Locator configuration must be a mapping: {self.path}"
            )

        unknown_document_fields = set(document) - {"locators"}
        if unknown_document_fields:
            raise LocatorConfigurationError(
                f"Locator configuration {self.path} has unknown top-level fields: "
                f"{sorted(unknown_document_fields)}"
            )

        definitions = document.get("locators")
        if not isinstance(definitions, dict):
            raise LocatorConfigurationError(
                f"Locator configuration must contain a 'locators' mapping: {self.path}"
            )
        if not definitions:
            raise LocatorConfigurationError(
                f"Locator configuration has no locator definitions: {self.path}"
            )

        validated: dict[str, dict[str, Any]] = {}
        for name, definition in definitions.items():
            if not isinstance(name, str) or not isinstance(definition, dict):
                raise LocatorConfigurationError(
                    f"Every locator in {self.path} must be a named mapping"
                )
            self._validate_definition(name, definition)
            validated[name] = definition
        return validated

    def _validate_definition(
        self,
        name: str,
        definition: dict[str, Any],
    ) -> None:
        strategy = self._required_string(definition, "strategy", name)
        if strategy not in _REQUIRED_FIELDS:
            raise LocatorConfigurationError(
                f"Locator {name!r} in {self.path} uses unsupported strategy "
                f"{strategy!r}"
            )

        required_fields = _REQUIRED_FIELDS[strategy]
        optional_fields = _OPTIONAL_FIELDS[strategy]
        missing_fields = required_fields - definition.keys()
        if missing_fields:
            raise LocatorConfigurationError(
                f"Locator {name!r} in {self.path} is missing fields: "
                f"{sorted(missing_fields)}"
            )

        unknown_fields = definition.keys() - required_fields - optional_fields
        if unknown_fields:
            raise LocatorConfigurationError(
                f"Locator {name!r} in {self.path} has unknown fields: "
                f"{sorted(unknown_fields)}"
            )

        for field in required_fields - {"strategy"}:
            self._required_string(definition, field, name)

        exact = definition.get("exact", False)
        if not isinstance(exact, bool):
            raise LocatorConfigurationError(
                f"Locator {name!r} in {self.path} must use a boolean 'exact' value"
            )

        if "name" in definition:
            self._required_string(definition, "name", name)

    def _required_string(
        self,
        definition: dict[str, Any],
        field: str,
        locator_name: str,
    ) -> str:
        value = definition.get(field)
        if not isinstance(value, str) or not value:
            raise LocatorConfigurationError(
                f"Locator {locator_name!r} in {self.path} requires string {field!r}"
            )
        return value
