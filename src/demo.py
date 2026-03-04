"""
Week 1 Live Demo functions.

Tip for teaching:
- Start with tests failing.
- Fix ONE thing.
- Re-run tests.
- Repeat.
"""

from __future__ import annotations

from typing import Optional


def add(a: int, b: int) -> int:
    """Return a + b."""
    return a + b


def is_even(n: int) -> bool:
    """Return True if n is even."""
    return n % 2 == 0


def first_index(nums: list[int], target: int) -> Optional[int]:
    """
    Return the first index of target in nums, or None if not found.
    """
    for i, value in enumerate(nums):
        if value == target:
            return i
    return None


def last_index(nums: list[int], target: int) -> Optional[int]:
    """
    Return the last index of target in nums, or None if not found.

    NOTE (demo option):
    Uncomment the buggy implementation below to *start with failing tests*,
    then fix it live.

    Bug idea: return the first match instead of the last.
    """

    # --- CORRECT IMPLEMENTATION ---
    last: Optional[int] = None
    for i, value in enumerate(nums):
        if value == target:
            last = i
    return last

    # --- BUGGY VERSION (for live demo) ---
    # for i, value in enumerate(nums):
    #     if value == target:
    #         return i
    # return None