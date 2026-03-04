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



def is_even(n: int) -> bool:



def first_index(nums: list[int], target: int) -> Optional[int]:



def last_index(nums: list[int], target: int) -> Optional[int]:
    """
    Return the last index of target in nums, or None if not found.

    NOTE (demo option):
    Uncomment the buggy implementation below to *start with failing tests*,
    then fix it live.

    """



    # --- BUGGY VERSION (for live demo) ---
    for i, value in enumerate(nums):
         if value == target:
             return i
     return None
