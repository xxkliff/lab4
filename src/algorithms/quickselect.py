def quickselect(values: list, k: int) -> int:
    """
    Находит элемент в отсортированном порядке.

    :param values: список целых чисел, который остаётся без изменений
    :param k: индекс с нуля
    :return: значение на позиции k
    :raises TypeError: вход не является списком или k не является целым числом
    :raises IndexError: индекс k выходит за границы списка
    """
    if not isinstance(values, list):
        raise TypeError("ожидается список")
    if not isinstance(k, int) or isinstance(k, bool):
        raise TypeError("индекс должен быть целым числом")
    if not 0 <= k < len(values):
        raise IndexError("индекс выходит за границы списка")

    items = values

    while True:
        pivot = items[len(items) // 2]
        smaller: list = []
        larger: list = []
        equal_count = 0

        for item in items:
            if item < pivot:
                smaller.append(item)
            elif item > pivot:
                larger.append(item)
            else:
                equal_count += 1

        if k < len(smaller):
            items = smaller
        elif k < len(smaller) + equal_count:
            return pivot
        else:
            k -= len(smaller) + equal_count
            items = larger
