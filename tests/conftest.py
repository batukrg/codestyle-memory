import os

import pytest


@pytest.fixture(autouse=True)
def clean_settings_environment(monkeypatch):
    """Hide the developer's own CODESTYLE_ variables, so tests see only what they set."""
    for name in list(os.environ):
        # Settings matches variable names case-insensitively.
        if name.upper().startswith("CODESTYLE_"):
            monkeypatch.delenv(name)
