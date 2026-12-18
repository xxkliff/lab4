import csv
from collections.abc import Callable, Sequence
from pathlib import Path
from statistics import median
from time import perf_counter_ns

from algorithms.generators import (
    generate_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reversed,
    generate_sorted,
)
from algorithms.sorting import insertion_sort, merge_sort

_GENERATORS: dict = {
    "random": generate_random,
    "sorted": generate_sorted,
    "reversed": generate_reversed,
    "nearly_sorted": generate_nearly_sorted,
    "duplicates": generate_duplicates,
}
_SORTS: dict = {
    "insertion_sort": insertion_sort,
    "merge_sort": merge_sort,
}
_COLUMNS = ("dataset", "size", "algorithm", "repeats", "median_ms")


def _measure(sort: Callable, original: list, repeats: int) -> float:
    """Возвращает медиану времени сортировки в мс."""
    samples: list = []
    for _ in range(repeats):
        values = original.copy()
        start = perf_counter_ns()
        result = sort(values)
        end = perf_counter_ns()
        del result
        samples.append(end - start)
    return median(samples) / 1_000_000


def run_benchmark(sizes: Sequence = (100, 1500, 12000), repeats: int = 5, seed: int = 34) -> list:
    """Возвращает по строке замеров для каждого набора."""
    if repeats < 5:
        raise ValueError("нужно не менее 5 повторов")
    if not sizes or any(size <= 0 for size in sizes):
        raise ValueError("размеры наборов должны быть положительными")

    results: list = []
    for size in sizes:
        for dataset, generate in _GENERATORS.items():
            original = generate(size, seed)
            for algorithm, sort in _SORTS.items():
                median_ms = round(_measure(sort, original, repeats), 6)
                results.append((dataset, size, algorithm, repeats, median_ms))
    return results


def write_reports(results: list, directory: Path) -> None:
    """Сохраняет результаты в benchmark.csv."""
    with (directory / "benchmark.csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(_COLUMNS)
        writer.writerows(results)


if __name__ == "__main__":
    write_reports(run_benchmark(), Path.cwd())
