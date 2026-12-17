import pytest

from algorithms.errors import EmptyStackError
from algorithms.stack import Stack


def test_stack_order_and_size() -> None:
    stack: Stack = Stack()
    assert len(stack) == 0
    assert not stack

    stack.push(5)
    stack.push(0)
    assert len(stack) == 2
    assert stack
    assert stack.peek() == 0
    assert len(stack) == 2

    assert stack.pop() == 0
    assert len(stack) == 1
    assert stack.peek() == 5
    assert stack.pop() == 5
    assert len(stack) == 0
    assert not stack


def test_peek_empty_stack() -> None:
    stack = Stack()
    with pytest.raises(EmptyStackError):
        stack.peek()


def test_pop_empty_stack() -> None:
    stack = Stack()
    with pytest.raises(EmptyStackError):
        stack.pop()


def test_stacks_are_independent() -> None:
    first: Stack = Stack()
    second: Stack = Stack()
    first.push(5)
    assert not second
