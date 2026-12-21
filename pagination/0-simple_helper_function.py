#!/usr/bin/env python3
"""
Helper module for pagination that computes list index ranges.
"""
from typing import Tuple


def index_range(page: int, page_size: int) -> Tuple[int, int]:
    """
    Return a tuple with the start and end indexes for the given
    1-indexed page number and page size.
    """
    start: int = (page - 1) * page_size
    end: int = start + page_size
    return (start, end)
