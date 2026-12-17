from typing import Any

import pytest

from algorithms.quickselect import quickselect


@pytest.mark.parametrize(
    "values",
    [[5], [1, 2, 3, 4], [4, 3, 2, 1], [4, -3, 4, 0, -3], [2, 2, 2, 2]],
)
def test_quickselect(values: list) -> None:
    original = values.copy()
    for index, expected in enumerate(sorted(original)):
        assert quickselect(values, index) == expected

    assert values == original


@pytest.mark.parametrize(("values", "k"), [([], 0), ([1], -1), ([1], 1)])
def test_quickselect_invalid_index(values: list, k: int) -> None:
    with pytest.raises(IndexError):
        quickselect(values, k)


@pytest.mark.parametrize(("values", "k"), [((1, 2), 0), ([1, 2], 0.0), ([1, 2], True)])
def test_quickselect_invalid_type(values: Any, k: Any) -> None:
    with pytest.raises(TypeError):
        quickselect(values, k)
