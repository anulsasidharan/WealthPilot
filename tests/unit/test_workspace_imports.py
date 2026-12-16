"""P1-1: every workspace package is importable (NFR-18 modular monolith skeleton)."""

import importlib

import pytest


@pytest.mark.parametrize(
    "module",
    [
        "app",
        "tax_engine",
        "finance_engine",
        "scenario_engine",
        "rules_registry",
        "ai_orchestration",
    ],
)
def test_workspace_module_importable(module: str) -> None:
    assert importlib.import_module(module) is not None
