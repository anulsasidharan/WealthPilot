"""P2-1: money module and float ban (NFR-2, ADR-0002). Rounding and cents tests (§6)."""

import ast
from decimal import Decimal
from pathlib import Path

import pytest
from hypothesis import given
from hypothesis import strategies as st
from tax_engine.common.money import (
    MoneyError,
    format_money,
    money,
    round_money,
    round_rate,
    to_decimal,
)

D = Decimal


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("1234.504", "1234.50"),  # below tie
        ("1234.505", "1234.51"),  # tie rounds up
        ("1234.506", "1234.51"),  # above tie
        ("-1234.505", "-1234.51"),  # tie away from zero
        ("0.005", "0.01"),
        ("0.004", "0.00"),
        ("10", "10.00"),
    ],
)
def test_money_rounds_half_up_to_cents(raw: str, expected: str) -> None:
    assert money(raw) == D(expected)
    assert str(money(raw)) == expected


def test_round_money_keeps_two_places_exponent() -> None:
    assert round_money(D("5")).as_tuple().exponent == -2


def test_round_rate_six_places() -> None:
    assert round_rate(D("0.0505005")) == D("0.050501")


@pytest.mark.parametrize("bad", [1.5, 0.1, True, None, [], "abc", "", "NaN", "Infinity"])
def test_to_decimal_rejects_bad_input(bad: object) -> None:
    with pytest.raises(MoneyError):
        to_decimal(bad)  # type: ignore[arg-type]


def test_float_cannot_sneak_in_via_money() -> None:
    with pytest.raises(MoneyError):
        money(0.1)  # type: ignore[arg-type]


def test_round_money_rejects_non_finite_and_overflow() -> None:
    with pytest.raises(MoneyError):
        round_money(D("NaN"))
    with pytest.raises(MoneyError):
        round_money(D("1e60"))
    with pytest.raises(MoneyError):
        money("1e999999")


def test_format_money_never_uses_exponent() -> None:
    assert format_money(D("1E+3")) == "1000.00"
    assert format_money(D("1234.5")) == "1234.50"
    assert format_money(D("-0.001")) == "0.00"


def test_decimal_int_and_str_accepted() -> None:
    assert to_decimal(5) == D("5")
    assert to_decimal(" 1.10 ") == D("1.10")
    assert to_decimal(D("2.5")) == D("2.5")


@given(st.decimals(min_value=D("-1e12"), max_value=D("1e12"), allow_nan=False, places=6))
def test_rounding_is_idempotent_and_within_half_cent(value: Decimal) -> None:
    once = round_money(value)
    assert round_money(once) == once
    assert abs(once - value) <= D("0.005")


@given(
    st.decimals(min_value=D("0"), max_value=D("1e9"), allow_nan=False, places=2),
    st.decimals(min_value=D("0"), max_value=D("1e9"), allow_nan=False, places=2),
)
def test_rounding_is_monotonic(a: Decimal, b: Decimal) -> None:
    lo, hi = sorted((a, b))
    assert round_money(lo) <= round_money(hi)


# Engine packages must not use binary floating point (NFR-2). ruff has no rule for this,
# so the lint-equivalent gate is an AST scan that runs in CI with pytest.
ENGINE_PACKAGES = ["tax_engine", "finance_engine", "scenario_engine", "rules_registry"]
REPO = Path(__file__).resolve().parents[2]


def _float_violations(source: str) -> list[int]:
    lines: list[int] = []
    for node in ast.walk(ast.parse(source)):
        is_float_name = isinstance(node, ast.Name) and node.id == "float"
        is_float_literal = isinstance(node, ast.Constant) and isinstance(node.value, float)
        if is_float_name or is_float_literal:
            lines.append(node.lineno)  # type: ignore[attr-defined]
    return lines


def test_float_detector_catches_violations() -> None:
    assert _float_violations("x: float = 1") == [1]
    assert _float_violations("y = 0.5") == [1]
    assert _float_violations("z = float('1')") == [1]
    assert _float_violations("a = Decimal('0.5')") == []


@pytest.mark.parametrize("package", ENGINE_PACKAGES)
def test_no_float_in_engine_package(package: str) -> None:
    offenders = [
        f"{path.relative_to(REPO)}:{line}"
        for path in (REPO / "packages" / package / "src").rglob("*.py")
        for line in _float_violations(path.read_text(encoding="utf-8"))
    ]
    assert offenders == []
