"""
File: insertion_sort.py
Author: Keona Truitt
Course: AD 325
Description:
This program implements the Insertion Sort algorithm.
The program sorts a list of integers in ascending order.
"""


def insertion_sort(numbers):
    # Loop through the list starting at the second element
    for i in range(1, len(numbers)):

        # Store the current value
        current_value = numbers[i]

        # Start comparing with the previous element
        j = i - 1

        # Shift larger values one position to the right
        while j >= 0 and numbers[j] > current_value:
            numbers[j + 1] = numbers[j]
            j -= 1

        # Insert the current value into the correct position
        numbers[j + 1] = current_value

    return numbers


def insertion_sort_by_key(items, key_index):
    # Loop through the list starting at the second item
    for i in range(1, len(items)):

        # Store the current tuple/object
        current_item = items[i]

        # Start comparing with the previous item
        j = i - 1

        # Shift items only when the key is greater than the current key
        while j >= 0 and items[j][key_index] > current_item[key_index]:
            items[j + 1] = items[j]
            j -= 1

        # Insert the item into the correct position
        items[j + 1] = current_item

    return items


# Example usage
if __name__ == "__main__":

    random_numbers = [64, 34, 25, 12, 22, 11, 90]

    print("Original List:")
    print(random_numbers)

    sorted_numbers = insertion_sort(random_numbers.copy())

    print("\nInsertion Sort:")
    print(sorted_numbers)

    stable_items = [(2, "A"), (1, "B"), (2, "C"), (1, "D"), (2, "E")]

    print("\nOriginal Tuple List:")
    print(stable_items)

    sorted_items = insertion_sort_by_key(stable_items.copy(), 0)

    print("\nStable Sort by First Value:")
    print(sorted_items)
