
from database import open_manager

def open_window(parent):
    open_manager(parent, "Evidence Management", "evidence")
# ==========================================
# ALGORITHM: Bubble Sort by Priority
# ==========================================
def bubble_sort_by_priority(evidence_list):
    """
    Sorts a list of evidence records by priority.
    Assumes priority is at index 3 (or adjust based on your database structure).
    """
    n = len(evidence_list)
    
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            # Assuming your data is a list of tuples/lists: (id, type, name, priority)
            # You may need to change the number [3] to match where "priority" is in your database
            if evidence_list[j][3] > evidence_list[j + 1][3]:
                # Swap if the current priority is greater than the next
                evidence_list[j], evidence_list[j + 1] = evidence_list[j + 1], evidence_list[j]
                swapped = True
        if not swapped:
            break
            
    return evidence_list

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