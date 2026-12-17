from collections.abc import Callable
from random import Random

import pytest

from algorithms.sorting import insertion_sort, merge_sort


@pytest.mark.parametrize("sort", [insertion_sort, merge_sort])
@pytest.mark.parametrize(
    "values",
    [[], [3], [-3, 0, 2, 5], [5, 2, 0, -3], [3, -1, 3, 0, -1]],
)
def test_sort(sort: Callable, values: list) -> None:
    original = values.copy()
    result = sort(values)

    assert result == sorted(original)
    assert result is not values
    assert values == original


@pytest.mark.parametrize("sort", [insertion_sort, merge_sort])
def test_sort_random_arrays(sort: Callable) -> None:
    rng = Random(34)
    for size in (2, 9, 100, 1000):
        values = [rng.randint(-size, size) for _ in range(size)]
        assert sort(values) == sorted(values)


@pytest.mark.parametrize("sort", [insertion_sort, merge_sort])
def test_sort_stable(sort: Callable) -> None:
    values = [(2, "а"), (1, "б"), (2, "в"), (1, "г"), (2, "д")]
    original = values.copy()
    expected = [(1, "б"), (1, "г"), (2, "а"), (2, "в"), (2, "д")]

    assert sort(values, key=lambda item: item[0]) == expected
    assert values == original


@pytest.mark.parametrize("sort", [insertion_sort, merge_sort])
@pytest.mark.parametrize("values", [(1, 2), None, [1, "2"]])
def test_sort_invalid_input(sort: Callable, values: object) -> None:
    with pytest.raises(TypeError):
        sort(values)
