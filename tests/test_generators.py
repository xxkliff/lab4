from collections.abc import Callable
from itertools import pairwise
from random import getstate

import pytest

from algorithms.generators import (
    generate_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reversed,
    generate_sorted,
)

GENERATORS = [
    generate_random,
    generate_sorted,
    generate_reversed,
    generate_nearly_sorted,
    generate_duplicates,
]


@pytest.mark.parametrize("generate", GENERATORS)
def test_sizes(generate: Callable) -> None:
    assert generate(0, 34) == []
    assert len(generate(1, 34)) == 1
    assert len(generate(100, 34)) == 100


@pytest.mark.parametrize("generate", GENERATORS)
def test_seed(generate: Callable) -> None:
    state = getstate()
    first = generate(100, 34)
    second = generate(100, 35)

    assert generate(100, 34) == first
    assert second != first
    assert getstate() == state


@pytest.mark.parametrize("generate", GENERATORS)
def test_negative_size(generate: Callable) -> None:
    with pytest.raises(ValueError):
        generate(-1, 34)


def test_ordered() -> None:
    forward = generate_sorted(100, seed=34)
    backward = generate_reversed(100, seed=34)
    nearly_sorted = generate_nearly_sorted(100, seed=34)

    assert forward == sorted(forward)
    assert backward == sorted(backward, reverse=True)
    assert sorted(nearly_sorted) == forward
    inversions = sum(a > b for a, b in pairwise(nearly_sorted))
    assert 0 < inversions <= 10


def test_random_and_duplicate() -> None:
    values = generate_random(100, seed=34)
    duplicates = generate_duplicates(100, seed=34)

    assert len(set(values)) > 5
    assert len(set(duplicates)) <= 5
