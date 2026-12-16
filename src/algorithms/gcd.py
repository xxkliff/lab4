
def _normalize(a: int, b: int) -> tuple:
    """Проверяет аргументы и возвращает их модули."""
    for value in (a, b):
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError("аргументы должны быть целыми числами")
    return abs(a), abs(b)


def gcd_iterative(a: int, b: int) -> int:
    """
    Находит нод двух целых чисел.

    :param a: первое число
    :param b: второе число
    :return: нод, для двух нулей возвращает 0
    :raises TypeError: один из аргументов не является целым числом
    """
    a, b = _normalize(a, b)

    while b:
        a, b = b, a % b

    return a


def _gcd_recursive(a: int, b: int) -> int:
    """Находит нод чисел рекурсивно."""
    if b == 0:
        return a
    return _gcd_recursive(b, a % b)


def gcd_recursive(a: int, b: int) -> int:
    """
    Находит нод двух целых чисел рекурсивно.

    :param a: первое число
    :param b: второе число
    :return: нод, для двух нулей возвращает 0
    :raises TypeError: один из аргументов не является целым числом
    :raises RecursionError: предел глубины рекурсии
    """
    a, b = _normalize(a, b)
    return _gcd_recursive(a, b)
