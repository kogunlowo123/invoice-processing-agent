"""Test configuration for Invoice Processing Agent."""

import pytest


@pytest.fixture
def agent_config():
    return {"name": "invoice-processing-agent", "category": "Finance"}
