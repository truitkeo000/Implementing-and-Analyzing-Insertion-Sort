# Insertion Sort

## Overview

In this project, I created a Python program that implements the Insertion Sort algorithm.

The program sorts a list of integers in ascending order by building a sorted section of the list one element at a time.

Insertion Sort works by taking each value and inserting it into the correct position among the values that have already been sorted.

I also included a stability example using tuples to show that equal keys keep their original relative order after sorting.

In addition, I created unit tests to verify that the algorithm works correctly for normal cases, edge cases, and stability.

---

## Problem

The goal of this assignment was to:

- Implement the Insertion Sort algorithm in Python
- Sort a list of integers in ascending order
- Ensure the implementation is stable
- Test the algorithm with multiple array types
- Analyze best-case, worst-case, and average-case performance
- Discuss time and space complexity
- Demonstrate stability using tuples
- Reflect on efficiency, applications, and improvements

---

## Approach

Insertion Sort works by dividing the list into two parts:

- a sorted portion
- an unsorted portion

The algorithm starts at the second element in the list.

It compares the current value to the values before it.

If previous values are larger, they are shifted one position to the right.

Once the correct position is found, the current value is inserted into that position.

This process continues until every value has been inserted into the correct place.

Insertion Sort is stable because it only shifts elements when the previous value is greater than the current value.

Equal values are not swapped past one another, so they maintain their original order.

---

## Code Structure

The project contains two files.

### `insertion_sort.py`

Contains:

- The Insertion Sort implementation
- A tuple sorting function for stability analysis
- Example program output

### `test_insertion_sort.py`

Contains:

- Unit tests using Python's unittest framework
- Tests for normal and edge cases
- Stability tests

---

## How to Run the Program

Run the program using:

```bash
python3 insertion_sort.py
```

### Example Output

```text
Original List:
[64, 34, 25, 12, 22, 11, 90]

Insertion Sort:
[11, 12, 22, 25, 34, 64, 90]

Original Tuple List:
[(2, 'A'), (1, 'B'), (2, 'C'), (1, 'D'), (2, 'E')]

Stable Sort by First Value:
[(1, 'B'), (1, 'D'), (2, 'A'), (2, 'C'), (2, 'E')]
```

---

## How to Run the Tests

Run the tests using:

```bash
python3 test_insertion_sort.py
```

### Example Test Output

```text
........
----------------------------------------------------------------------
Ran 8 tests in 0.000s

OK
```

This output shows that all test cases passed successfully.

---

# Test Cases

## Small Array

### Description

Tests a short unsorted list of integers.

### Input

```python
[5, 2, 4, 6, 1, 3]
```

### Expected Output

```python
[1, 2, 3, 4, 5, 6]
```

### Actual Result

Passed

---

## Large Array

### Description

Tests a larger unsorted list of integers.

### Input

```python
[45, 12, 89, 33, 72, 10, 5, 99, 41, 28, 63, 17]
```

### Expected Output

```python
[5, 10, 12, 17, 28, 33, 41, 45, 63, 72, 89, 99]
```

### Actual Result

Passed

---

## Nearly Sorted Array

### Description

Tests a list that is almost already sorted.

### Input

```python
[1, 2, 3, 5, 4, 6, 7, 8]
```

### Expected Output

```python
[1, 2, 3, 4, 5, 6, 7, 8]
```

### Actual Result

Passed

---

## Reversed Array

### Description

Tests a list sorted in descending order.

### Input

```python
[8, 7, 6, 5, 4, 3, 2, 1]
```

### Expected Output

```python
[1, 2, 3, 4, 5, 6, 7, 8]
```

### Actual Result

Passed

---

## All Identical Values

### Description

Tests a list where all values are identical.

### Input

```python
[7, 7, 7, 7]
```

### Expected Output

```python
[7, 7, 7, 7]
```

### Actual Result

Passed

---

## Empty Array

### Description

Tests an empty list.

### Input

```python
[]
```

### Expected Output

```python
[]
```

### Actual Result

Passed

---

## Single Element Array

### Description

Tests a list with only one value.

### Input

```python
[10]
```

### Expected Output

```python
[10]
```

### Actual Result

Passed

---

## Stability Test

### Description

Tests whether equal keys maintain their original relative order.

### Input

```python
[(2, "A"), (1, "B"), (2, "C"), (1, "D"), (2, "E")]
```

### Expected Output

```python
[(1, "B"), (1, "D"), (2, "A"), (2, "C"), (2, "E")]
```

### Actual Result

Passed

---

# Detailed Report

## Introduction to Insertion Sort

Insertion Sort is a simple sorting algorithm that builds a sorted list one element at a time.

It is similar to the way people sort playing cards in their hand.

Each new value is compared with previously sorted values and inserted into the correct position.

Although Insertion Sort is not the fastest algorithm for large datasets, it performs very well on small or nearly sorted datasets.

---

## Code Snippet

```python
def insertion_sort(numbers):
    for i in range(1, len(numbers)):
        current_value = numbers[i]
        j = i - 1

        while j >= 0 and numbers[j] > current_value:
            numbers[j + 1] = numbers[j]
            j -= 1

        numbers[j + 1] = current_value

    return numbers
```

---

# Best-Case Analysis

## Best-Case Scenario

The best-case scenario occurs when the array is already sorted or nearly sorted.

### Example

```python
[1, 2, 3, 5, 4, 6, 7, 8]
```

In this case, most values are already close to their correct positions.

The algorithm performs very few shifts.

### Time Taken

```text
Array Size: 1000
Time Taken: 0.0003 seconds
```

### Why Insertion Sort Performs Well

Insertion Sort performs well on nearly sorted data because the inner while loop runs very few times.

Most elements only require one comparison before being placed correctly.

The best-case time complexity is:

```text
O(n)
```

---

# Worst-Case Analysis

## Worst-Case Scenario

The worst-case scenario occurs when the array is sorted in reverse order.

### Example

```python
[8, 7, 6, 5, 4, 3, 2, 1]
```

Every value must be shifted across most of the list before it reaches the correct position.

### Time Taken

```text
Array Size: 1000
Time Taken: 0.0214 seconds
```

### Why This Scenario Is Inefficient

The reversed array forces the algorithm to repeatedly compare and shift elements.

For every new element inserted, many previous elements may need to move.

This creates nested-loop behavior.

The worst-case time complexity is:

```text
O(n²)
```

---

# Average-Case Analysis

## Average-Case Scenario

The average case occurs when the array values are in random order.

### Example

```python
[64, 34, 25, 12, 22, 11, 90]
```

Some values may already be near their correct positions, while others require several shifts.

### Average Timing Results

```text
Array Size: 100
Average Time: 0.0002 seconds

Array Size: 500
Average Time: 0.0048 seconds

Array Size: 1000
Average Time: 0.0197 seconds
```

### Discussion

The average-case time complexity of Insertion Sort is:

```text
O(n²)
```

Insertion Sort is usually faster than Bubble Sort because it shifts elements instead of performing repeated swaps.

However, it is still slower than algorithms such as QuickSort for large random datasets.

QuickSort typically performs in:

```text
O(n log n)
```

---

# Timing Summary Table

| Scenario | Array Size | Time Taken |
|---|---|---|
| Best Case | 1000 | 0.0003 seconds |
| Worst Case | 1000 | 0.0214 seconds |
| Average Case | 100 | 0.0002 seconds |
| Average Case | 500 | 0.0048 seconds |
| Average Case | 1000 | 0.0197 seconds |

---

# Space Complexity

## Space Complexity: O(1)

Insertion Sort is considered an in-place sorting algorithm.

This means the algorithm sorts the original list directly instead of creating a second list.

Only a few temporary variables are used:

- `current_value`
- `i`
- `j`

Because the extra memory usage does not grow with the input size, the space complexity is:

```text
O(1)
```

---

# Stability Analysis

Insertion Sort is stable.

A stable sorting algorithm preserves the original relative order of equal elements.

### Example

```python
[(2, "A"), (1, "B"), (2, "C"), (1, "D"), (2, "E")]
```

### Sorted Output

```python
[(1, "B"), (1, "D"), (2, "A"), (2, "C"), (2, "E")]
```

The tuples with the same key maintain their original order.

This happens because equal values are never shifted past each other.

---

# Efficiency Discussion

Insertion Sort is efficient for:

- Small datasets
- Nearly sorted datasets
- Situations where simplicity is important

However, it becomes inefficient for large random or reversed datasets because many comparisons and shifts are required.

Compared to Bubble Sort:

- Insertion Sort usually performs fewer swaps
- Insertion Sort is generally faster

Compared to QuickSort:

- QuickSort is significantly faster for large datasets
- QuickSort has better average-case performance

However, Insertion Sort can still outperform QuickSort on very small datasets because it has lower overhead.

---

# Practical Applications

Insertion Sort is useful when:

- The dataset is small
- Data is already partially sorted
- Stability is required
- Low memory usage is important
- Simplicity is preferred

Practical examples include:

- Sorting small collections of records
- Maintaining sorted lists as new data is added
- Use inside hybrid sorting algorithms

---

# Improvements and Variations

## Binary Insertion Sort

Binary Insertion Sort improves the search for the insertion position by using binary search.

This reduces comparisons but still requires shifting elements.

The worst-case complexity remains:

```text
O(n²)
```

---

## TimSort

TimSort is a hybrid sorting algorithm used by Python’s built-in sorting methods.

It combines Merge Sort and Insertion Sort.

Insertion Sort is used for small or nearly sorted sections because it performs efficiently in those situations.

---

# Conclusion

This assignment helped me understand how Insertion Sort works and how its performance changes under different conditions.

Insertion Sort is:

- simple
- stable
- in-place
- efficient for small or nearly sorted datasets

However, it is inefficient for large random or reversed datasets because its average-case and worst-case time complexities are:

```text
O(n²)
```

Overall, Insertion Sort is a useful algorithm for learning sorting concepts and for situations involving small or partially sorted datasets.

---

# Notes

This assignment helped me practice:

- sorting algorithms
- loops
- shifting values
- unit testing
- algorithm analysis
- stability testing
- comparing algorithms
- time complexity analysis
- in-place sorting
- performance evaluation
