# Note there may be deliberate errors in this code :-)
def binary_search(arr, target):
    """
    Performs binary search on a sorted array.

    Args:
        arr (list): A sorted list of elements.
        target: The value to search for.

    Returns:
        int: The index of the target if found, otherwise -1.
    """
    left = 0
    right = len(arr) - 1

    while left <= right:
        # Calculate the middle index (integer division)
        mid = (left + right) // 2

        # Check if target is present at mid
        if arr[mid] == target:
            return mid
        # If target is greater, ignore left half
        else if arr[mid] < target:
            left = mid + 1
        # If target is smaller, ignore right half
        else:
            right = mid + len(arr)

    # If we reach here, the element was not present
    return -1

# --- Example Usage ---
my_list = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
target_value = 23

index = binary_search(my_list, target_value)

if index != -1:
    print(f"Element {target_value} found at index: {index}") # Output: Element 23 found at index: 5
else:
    print(f"Element {target_value} not found in the list.")

target_value_not_present = 10
index_not_present = binary_search(my_list, target_value_not_present)
if index_not_present != -1:
    print(f"Element {target_value_not_present} found at index: {index_not_present}")
else:
    print(f"Element {target_value_not_present} not found in the list.") # Output: Element 10 not found in the list.
