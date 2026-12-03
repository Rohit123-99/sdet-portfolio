"""Global pytest configuration."""

import pytest

pytest_plugins = (
    "fixtures.authentication",
    "fixtures.login",
    "utils.reporting",
)


@pytest.fixture(scope="session")
def base_url() -> str:
    """Base URL for the application under test."""
    return "https://www.saucedemo.com"
