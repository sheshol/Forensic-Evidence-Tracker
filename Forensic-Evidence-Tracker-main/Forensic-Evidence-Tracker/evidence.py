from database import open_manager

def open_window(parent):
    open_manager(parent, "Evidence Management", "evidence")

# ==========================================
# ALGORITHM: Bubble Sort by Priority
# ==========================================
def bubble_sort_by_priority(records, priority_index=3):
    n = len(records)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            # Compare the priority values (index 3 for cases table)
            if records[j][priority_index] > records[j + 1][priority_index]:
                records[j], records[j + 1] = records[j + 1], records[j]
                swapped = True
        if not swapped:
            break
    return records

# ==========================================
# TEST BLOCK (To prove it works for P4)
# ==========================================
if __name__ == "__main__":
    # Dummy data: (ID, Type, Description, Priority)
    # Unsorted priorities: 3, 1, 4, 2
    test_evidence = [
        ("EV001", "Hard Drive", "Suspicious drive", 3),
        ("EV002", "USB Stick", "Found at scene", 1),
        ("EV003", "Mobile Phone", "Locked iPhone", 4),
        ("EV004", "Laptop", "Dell XPS", 2)
    ]

    print("--- BEFORE SORTING ---")
    for item in test_evidence:
        print(f"ID: {item[0]} | Priority: {item[3]}")

    # Call the algorithm
    sorted_evidence = bubble_sort_by_priority(test_evidence)

    print("\n--- AFTER SORTING (Bubble Sort) ---")
    for item in sorted_evidence:
        print(f"ID: {item[0]} | Priority: {item[3]}")
