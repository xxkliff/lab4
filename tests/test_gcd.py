from collections.abc import Callable

import pytest

from algorithms.gcd import gcd_iterative, gcd_recursive


@pytest.mark.parametrize("gcd", [gcd_iterative, gcd_recursive])
@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (48, 18, 6),
        (18, 48, 6),
        (14, 25, 1),
        (12, 12, 12),
        (1, 42, 1),
        (-48, 18, 6),
        (48, -18, 6),
        (-48, -18, 6),
        (-12, 0, 12),
        (0, -12, 12),
        (0, 0, 0),
        (10**100, 6 * 10**98, 2 * 10**98),
    ],
)
def test_gcd_positive(gcd: Callable, a: int, b: int, expected: int) -> None:
    assert gcd(a, b) == expected


@pytest.mark.parametrize("gcd", [gcd_iterative, gcd_recursive])
@pytest.mark.parametrize(
    ("a", "b"),
    [
        ("12", 6),
        (12, 6.0),
        (None, 0),
        (0, None),
        (True, 6),
        (12, False),
    ],
)
def test_gcd_invalid_type(gcd: Callable, a: object, b: object) -> None:
    with pytest.raises(TypeError):
        gcd(a, b)
