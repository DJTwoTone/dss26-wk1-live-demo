from __future__ import annotations

import pytest

from src.demo import add, first_index, is_even, last_index


def test_add() -> None:
    assert add(2, 3) == 5
    assert add(-1, 1) == 0


@pytest.mark.parametrize(
    "n, expected",
    [(0, True), (1, False), (2, True), (-3, False), (-4, True)],
)
def test_is_even(n: int, expected: bool) -> None:
    assert is_even(n) is expected


def test_first_index_found() -> None:
    assert first_index([10, 20, 30], 20) == 1


def test_first_index_not_found() -> None:
    assert first_index([1, 2, 3], 9) is None


def test_last_index_found_once() -> None:
    assert last_index([1, 2, 3], 2) == 1


def test_last_index_duplicates() -> None:
    assert last_index([1, 2, 2, 2, 3], 2) == 3
    assert last_index([5, 5, 5], 5) == 2


def test_last_index_empty() -> None:
    assert last_index([], 1) is None