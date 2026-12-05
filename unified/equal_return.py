"""Pure, research-only allocation for mutually exclusive win selections.

Odds must come from separately verified, pre-start public snapshots. This
calculates indicative gross returns, never odds at settlement or actual bets.
"""
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation


@dataclass(frozen=True)
class Equalized:
    stakes: tuple
    indicative_returns: tuple
    min_indicative_return: int
    composite_odds: Decimal


def equalize_win(selected, *, budget_jpy=10_000, unit_jpy=100):
    """Maximize the lowest indicative return at the given unit, deterministically.

    selected: iterable of (distinct horse number, decimal win odds). Missing
    or invalid inputs fail closed, so callers must exclude rather than impute.
    """
    if type(budget_jpy) is not int or type(unit_jpy) is not int or unit_jpy != 100 or budget_jpy <= 0 or budget_jpy % unit_jpy:
        raise ValueError("Invalid paper budget")
    if budget_jpy > 10_000:
        raise ValueError("Paper budget exceeds 10,000 JPY")
    rows = []
    seen = set()
    for n, v in selected:
        if type(n) is not int or not 1 <= n <= 30 or n in seen or isinstance(v, bool):
            raise ValueError("Invalid or repeated horse number")
        try:
            odds = Decimal(str(v))
        except InvalidOperation as e:
            raise ValueError("Missing or invalid pre-race odds") from e
        if not odds.is_finite() or not Decimal("1.0") <= odds <= Decimal("99999.9") or odds * 10 != (odds * 10).to_integral_value():
            raise ValueError("Missing or invalid pre-race odds")
        rows.append((n, int(odds * unit_jpy), odds))
        seen.add(n)
    rows.sort()
    count = budget_jpy // unit_jpy
    if not 2 <= len(rows) <= count:
        raise ValueError("Need at least two eligible win selections")
    lo, hi = 0, min(payout * count for _, payout, _ in rows) + 1

    def sizes(target):
        return [max(1, (target + payout - 1) // payout) for _, payout, _ in rows]

    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if sum(sizes(mid)) <= count:
            lo = mid
        else:
            hi = mid
    bets = sizes(lo)
    for _ in range(count - sum(bets)):
        i = min(range(len(rows)), key=lambda k: (bets[k] * rows[k][1], rows[k][0]))
        bets[i] += 1
    indicative = tuple((n, units * payout) for (n, payout, _), units in zip(rows, bets))
    return Equalized(
        tuple((n, units * unit_jpy) for (n, _, _), units in zip(rows, bets)),
        indicative,
        min(amount for _, amount in indicative),
        Decimal(1) / sum(Decimal(1) / odds for _, _, odds in rows),
    )
