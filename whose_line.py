from typing import List, Any
import os


def avg_diff(list1: List[int], list2: List[int]) -> float:
    """Returns the average difference of each item in the given lists."""
    return sum(abs(a - b) for a, b in zip(list1, list2)) / len(list1)


def no_whitespace(lst: List[str]) -> List[str]:
    """Returns the given strings without whitespaces at the beginning"""
    return [string.lstrip() for string in lst]


def remove_line_whitespace(string: str) -> str:
    """Removes whitespaces from the ending and beginning of the given string"""
    return string.strip()


def has_dup(lst: List[Any]) -> bool:
    """Returns wether or not a list contains duplicate elements."""
    return len(lst) != len(set(lst))


def flatten(lst: List[List[Any]]) -> List[Any]:
    """Merges a list of lists to a single list containing all elements."""
    return [item for list_item in lst for item in list_item]


def grep(folder: str, string: str) -> List[str]:
    """Returns a list of all files in the given folder that contain the string in their data."""
    return [file for file in os.listdir(folder) if os.path.isfile(os.path.join(folder, file)) and any(string in line for line in (f := open(os.path.join(folder, file), errors="ignore"))) and not f.close()]
