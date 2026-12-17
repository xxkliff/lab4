from collections.abc import Callable


def _items_with_keys(values: list, key: Callable | None) -> list:
    """Проверяет вход и вычисляет ключ один раз для каждого элемента."""
    if not isinstance(values, list):
        raise TypeError("ожидается список")
    if key is None:
        return [(value, value) for value in values]
    if not callable(key):
        raise TypeError("key должен быть вызываемым объектом")
    return [(key(value), value) for value in values]


def insertion_sort(values: list, *, key: Callable | None = None) -> list:
    """
    Сортирует список через вставки.

    :param values: исходный список
    :param key: функция для получения ключа
    :return: новый список в порядке возрастания и сохранением порядка
    :raises TypeError: вход не является списком, key не вызывается или ключи несравнимы
    """
    items = _items_with_keys(values, key)

    for index in range(1, len(items)):
        current = items[index]
        current_key = current[0]
        position = index
        while position > 0 and current_key < items[position - 1][0]:
            items[position] = items[position - 1]
            position -= 1
        items[position] = current

    return [value for _, value in items]


def _merge(left: list, right: list) -> list:
    """Мёрджит две отсортированные части, если равны берёт элемент слева."""
    result: list = []
    i = j = 0

    while i < len(left) and j < len(right):
        if right[j][0] < left[i][0]:
            result.append(right[j])
            j += 1
        else:
            result.append(left[i])
            i += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def _merge_sort(items: list) -> list:
    """Делит список пополам и мёрджит отсортированные части."""
    if len(items) <= 1:
        return items

    middle = len(items) // 2
    left = _merge_sort(items[:middle])
    right = _merge_sort(items[middle:])
    return _merge(left, right)


def merge_sort(values: list, *, key: Callable | None = None) -> list:
    """
    Сортирует копию списка.

    :param values: исходный список
    :param key: функция для получения ключа сравнения
    :return: новый список в порядке возрастания с сохранением порядка равных элементов
    :raises TypeError: вход не является списком, key не вызывается или ключи несравнимы
    """
    items = _items_with_keys(values, key)
    return [value for _, value in _merge_sort(items)]
