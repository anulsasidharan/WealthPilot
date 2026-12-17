"""Decimal money and the single place rounding happens (NFR-2, ADR-0002, §6).

Money is ``decimal.Decimal`` built from strings or ints, never ``float``. All rounding in
the engine packages goes through ``round_money`` / ``round_rate`` here.

> ASSUMPTION: round half up (away from zero on exact ties) to the cent. The problem statement
> requires cent-level tests but names no rule; CRA payroll tables and individual formulas may
> specify otherwise, so this default needs CPA confirmation before a tax year is approved.
"""

from decimal import ROUND_HALF_UP, Context, Decimal, InvalidOperation, localcontext

__all__ = [
    "CENT",
    "RATE_QUANTUM",
    "ZERO",
    "MoneyError",
    "format_money",
    "money",
    "round_money",
    "round_rate",
    "to_decimal",
]

CENT = Decimal("0.01")  # NUMERIC(18,2)
RATE_QUANTUM = Decimal("0.000001")  # NUMERIC(9,6)
ZERO = Decimal("0")

_ROUNDING = ROUND_HALF_UP
# Fixed context so results never depend on ambient thread/global decimal settings.
_PRECISION = 40


class MoneyError(ValueError):
    """Invalid money input: float, bool, non-finite, unparsable or out of range."""


def _context() -> Context:
    return Context(prec=_PRECISION, rounding=_ROUNDING, traps=[InvalidOperation])


def to_decimal(value: str | int | Decimal) -> Decimal:
    """Exact conversion. Rejects ``float`` (and ``bool``) so binary error cannot enter."""
    if isinstance(value, bool) or not isinstance(value, str | int | Decimal):
        raise MoneyError(f"unsupported money type: {type(value).__name__}")
    try:
        result = Decimal(value.strip() if isinstance(value, str) else value)
    except InvalidOperation:
        raise MoneyError("value is not a valid decimal number") from None
    if not result.is_finite():
        raise MoneyError("value must be finite")
    return result


def _quantize(value: Decimal, quantum: Decimal) -> Decimal:
    if not value.is_finite():
        raise MoneyError("value must be finite")
    with localcontext(_context()):
        try:
            result = value.quantize(quantum, rounding=_ROUNDING)
        except InvalidOperation:
            raise MoneyError("value out of range") from None
    # Never emit negative zero ("-0.00").
    return abs(result) if result.is_zero() else result


def round_money(value: Decimal) -> Decimal:
    """Round to whole cents. The only sanctioned way to round currency."""
    return _quantize(value, CENT)


def round_rate(value: Decimal) -> Decimal:
    """Round a rate or ratio to six decimal places."""
    return _quantize(value, RATE_QUANTUM)


def money(value: str | int | Decimal) -> Decimal:
    """Parse an input and round to cents, e.g. ``money("1234.505") == Decimal("1234.51")``."""
    return round_money(to_decimal(value))


def format_money(value: Decimal) -> str:
    """API form: a plain decimal string with exactly two places, never exponent notation."""
    return format(round_money(value), "f")
