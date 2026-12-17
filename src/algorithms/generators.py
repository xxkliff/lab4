from random import Random


def _check_size(size: int) -> None:
    """Проверяет, что размер списка является неотрицательным целым числом."""
    if not isinstance(size, int) or isinstance(size, bool):
        raise TypeError("размер должен быть целым числом")
    if size < 0:
        raise ValueError("размер не может быть отрицательным")


def _ordered_values(size: int, rnd: Random) -> list:
    """Возрастающий список со случайным начальным значением."""
    start = rnd.randint(-size, size)
    return list(range(start, start + size))


def generate_random(size: int, seed: int | None = None) -> list:
    """size случайных чисел от -size до size."""
    _check_size(size)
    rnd = Random(seed)
    return [rnd.randint(-size, size) for _ in range(size)]


def generate_sorted(size: int, seed: int | None = None) -> list:
    """size последовательных чисел в порядке возрастания."""
    _check_size(size)
    return _ordered_values(size, Random(seed))


def generate_reversed(size: int, seed: int | None = None) -> list:
    """size последовательных чисел в обратном порядке."""
    return generate_sorted(size, seed)[::-1]


def generate_nearly_sorted(size: int, seed: int | None = None) -> list:
    """Возрастающий список с несколькими обменами соседних чисел."""
    _check_size(size)
    rnd = Random(seed)
    values = _ordered_values(size, rnd)

    if size >= 2:
        pair_starts = range(0, size - 1, 2)
        swaps = max(1, size // 20)
        for index in rnd.sample(pair_starts, swaps):
            values[index], values[index + 1] = values[index + 1], values[index]

    return values


def generate_duplicates(size: int, seed: int | None = None) -> list:
    """size чисел из диапазона."""
    _check_size(size)
    rnd = Random(seed)
    unique_count = min(5, max(1, size // 4))
    return [rnd.randrange(unique_count) for _ in range(size)]
