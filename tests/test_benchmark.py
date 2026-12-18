import csv
from pathlib import Path

import pytest

from algorithms import benchmark


@pytest.mark.parametrize(("sizes", "repeats"), [([], 5), ([0], 5), ([-10], 5), ([10], 4)])
def test_benchmark_invalid_options(sizes: list, repeats: int) -> None:
    with pytest.raises(ValueError):
        benchmark.run_benchmark(sizes, repeats)


def test_benchmark_csv(tmp_path: Path) -> None:
    csv_path = tmp_path / "benchmark.csv"
    benchmark.write_reports(benchmark.run_benchmark([10, 20]), tmp_path)

    with csv_path.open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    assert len(rows) == 20
    assert {row["size"] for row in rows} == {"10", "20"}
    assert {row["dataset"] for row in rows} == {
        "random", "sorted", "reversed", "nearly_sorted", "duplicates",
    }
    assert {row["algorithm"] for row in rows} == {"insertion_sort", "merge_sort"}
    assert {row["repeats"] for row in rows} == {"5"}
