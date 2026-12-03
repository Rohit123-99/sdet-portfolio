import pytest


@pytest.fixture
def valid_credentials() -> dict[str, str]:
    """Credentials for SauceDemo's standard user."""
    return {
        "username": "standard_user",
        "password": "secret_sauce",
    }
