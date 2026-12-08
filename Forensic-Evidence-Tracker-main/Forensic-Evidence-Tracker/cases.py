from typing import Protocol
from database import open_manager

class CaseItem(Protocol):
    priority: str

PRIORITY_MAP = {
    "High": 3,
    "Medium": 2,
    "Low":  1,
}

def bubble_sort_cases[T: CaseItem](case_list: list[T]) -> list[T]:
    """Sorts a list of cases from highest priority to lowest priority."""
    n = len(case_list)

    for i in range(n):
        swapped = False

        for j in range(n - i - 1):
            # Assuming 3 is the highest priority and 1 is the lowest.
            current_priority = PRIORITY_MAP.get(case_list[j].priority, 0)
            next_priority = PRIORITY_MAP.get(case_list[j + 1].priority, 0)

            if current_priority < next_priority:
                case_list[j], case_list[j + 1] = case_list[j + 1], case_list[j]
                swapped = True

        # Stop early if the list is already sorted.
        if not swapped:
            break

    return case_list

def open_window(parent):
    open_manager(parent, "Investigation Case Management", "cases")
