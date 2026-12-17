from algorithms.errors import EmptyStackError


class Stack:
    """Стек, в котором первым извлекается последний добавленный элемент."""

    def __init__(self) -> None:
        """Создаёт пустой стек."""
        self._items: list = []

    def push(self, item: object) -> None:
        """Добавляет элемент на вершину стека."""
        self._items.append(item)

    def pop(self) -> object:
        """
        Извлекает верхний элемент.

        :raises EmptyStackError: стек пуст
        """
        if not self._items:
            raise EmptyStackError("стек пуст")
        return self._items.pop()

    def peek(self) -> object:
        """
        Возвращает верхний элемент без извлечения.

        :raises EmptyStackError: стек пуст
        """
        if not self._items:
            raise EmptyStackError("стек пуст")
        return self._items[-1]

    def __len__(self) -> int:
        """Возвращает число элементов в стеке."""
        return len(self._items)

    def __bool__(self) -> bool:
        """Проверяет, есть ли элементы в стеке."""
        return bool(self._items)
