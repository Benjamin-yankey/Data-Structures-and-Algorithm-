

def linear_search(unsorted_list, target):
    """
    Search through UNSORTED list (interns)
    Must check every single item one by one
    """
    for employee_id in unsorted_list:
        if employee_id == target:
            return True
    return False


def binary_search(sorted_list, target):
    """
    Search through SORTED list (managers) 
    Uses divide-and-conquer: splits list in half each time
    """
    left = 0
    right = len(sorted_list) - 1
    
    while left <= right:
        middle = (left + right) // 2
        
        if sorted_list[middle] == target:
            return True
        elif sorted_list[middle] > target:
            right = middle - 1  # Search left half
        else:
            left = middle + 1   # Search right half
    
    return False


def find_employee(department, target_id):
    """
    Main search function: searches entire company recursively
    Returns True if employee found, False otherwise
    """
    # STEP 1: Check interns (unsorted - use linear search)
    if linear_search(department['interns'], target_id):
        return True
    
    # STEP 2: Check managers (sorted - use binary search)
    if binary_search(department['managers'], target_id):
        return True
    
    # STEP 3: Recursively check all sub-departments
    for sub_dept in department['subDepartments']:
        if find_employee(sub_dept, target_id):
            return True
    
    # Not found in this department or any sub-departments
    return False


# ============================================
# COMPANY STRUCTURE
# ============================================

megacorp = {
    "name": "Head Office",
    "interns": [902, 14, 7],           # Unsorted
    "managers": [100, 200, 300, 400, 500],  # Sorted
    "subDepartments": [
        {
            "name": "Sales",
            "interns": [55, 12],
            "managers": [101, 102, 103, 104],
            "subDepartments": []
        },
        {
            "name": "Engineering",
            "interns": [99, 88],  # Employee #88 is here!
            "managers": [201, 202, 203],
            "subDepartments": [
                {
                    "name": "Mobile",
                    "interns": [33],
                    "managers": [301, 302],
                    "subDepartments": []
                },
                {
                    "name": "Web",
                    "interns": [44],
                    "managers": [401, 402],
                    "subDepartments": []
                },
                {
                    "name": "AI",
                    "interns": [77],
                    "managers": [501, 502, 503],
                    "subDepartments": []
                }
            ]
        },
        {
            "name": "HR",
            "interns": [21],
            "managers": [601, 602, 603],
            "subDepartments": []
        }
    ]
}


# ============================================
# SEARCH FOR EMPLOYEE #88
# ============================================

employee_id = 88

if find_employee(megacorp, employee_id):
    print(f"Employee #{employee_id} found in MegaCorp!")
else:
    print(f"Employee #{employee_id} not found in MegaCorp.")


# ============================================
# TEST WITH OTHER IDs
# ============================================

print("\nTesting other employee IDs:")
test_ids = [88, 102, 501, 999, 7]

for emp_id in test_ids:
    found = find_employee(megacorp, emp_id)
    status = "FOUND" if found else "NOT FOUND"
    print(f"Employee #{emp_id}: {status}") 