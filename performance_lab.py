# 🔍 Problem 1: Find Most Frequent Element
# Given a list of integers, return the value that appears most frequently.
# If there's a tie, return any of the most frequent.
#
# Example:
# Input: [1, 3, 2, 3, 4, 1, 3]
# Output: 3

def most_frequent(numbers):
    if not numbers:
        return None

    counts = {}
    for num in numbers:
        counts[num] = counts.get(num, 0) + 1

    return max(counts, key=counts.get)

"""
Time and Space Analysis for problem 1:
- Best-case: O(n) — must count all elements.
- Worst-case: O(n) — still must scan entire list.
- Average-case: O(n).
- Space complexity: O(n) for the dictionary storing counts.
- Why this approach? Counting with a dictionary gives O(1) average updates and fast lookup.
- Could it be optimized? Not asymptotically; any solution must inspect all elements.
"""


# 🔍 Problem 2: Remove Duplicates While Preserving Order
# Write a function that returns a list with duplicates removed but preserves order.
#
# Example:
# Input: [4, 5, 4, 6, 5, 7]
# Output: [4, 5, 6, 7]

def remove_duplicates(nums):
    seen = set()
    result = []
    for n in nums:
        if n not in seen:
            seen.add(n)
            result.append(n)
    return result

"""
Time and Space Analysis for problem 2:
- Best-case: O(n) — must scan list once.
- Worst-case: O(n).
- Average-case: O(n).
- Space complexity: O(n) for the set and result list.
- Why this approach? A set gives O(1) membership checks while the list preserves order.
- Could it be optimized? No faster asymptotic solution exists because all elements must be examined.
"""


# 🔍 Problem 3: Return All Pairs That Sum to Target
# Write a function that returns all unique pairs of numbers in the list that sum to a target.
# Order of output does not matter. Assume input list has no duplicates.
#
# Example:
# Input: ([1, 2, 3, 4], target=5)
# Output: [(1, 4), (2, 3)]

def find_pairs(nums, target):
    seen = set()
    pairs = []

    for num in nums:
        complement = target - num
        if complement in seen:
            pairs.append((complement, num))
        seen.add(num)

    return pairs

"""
Time and Space Analysis for problem 3:
- Best-case: O(n) — single pass.
- Worst-case: O(n).
- Average-case: O(n).
- Space complexity: O(n) for the set storing seen values.
- Why this approach? A set allows O(1) average lookup, making pair detection efficient.
- Could it be optimized? Sorting + two pointers is also O(n log n), but this approach is faster at O(n).
"""


# 🔍 Problem 4: Simulate List Resizing (Amortized Cost)
# Create a function that adds n elements to a list that has a fixed initial capacity.
# When the list reaches capacity, simulate doubling its size by creating a new list
# and copying all values over (simulate this with print statements).
#
# Example:
# add_n_items(6) → should print when resizing happens.

def add_n_items(n):
    capacity = 2
    size = 0
    arr = [None] * capacity

    for i in range(n):
        if size == capacity:
            print(f"Resizing from {capacity} to {capacity * 2}")
            new_arr = [None] * (capacity * 2)
            for j in range(size):
                new_arr[j] = arr[j]
            arr = new_arr
            capacity *= 2

        arr[size] = i
        size += 1

    return arr[:size]

"""
Time and Space Analysis for problem 4:
- Resizes happen whenever size == capacity.
- Worst-case for a single append: O(n) due to copying during resize.
- Amortized time per append: O(1) because doubling spreads the cost.
- Space complexity: O(n) for the final array.
- Why does doubling reduce cost? It ensures resizes happen rarely, making average cost low.
"""


# 🔍 Problem 5: Compute Running Totals
# Write a function that takes a list of numbers and returns a new list
# where each element is the sum of all elements up to that index.
#
# Example:
# Input: [1, 2, 3, 4]
# Output: [1, 3, 6, 10]

def running_total(nums):
    result = []
    total = 0
    for n in nums:
        total += n
        result.append(total)
    return result

"""
Time and Space Analysis for problem 5:
- Best-case: O(n) — must compute each prefix sum.
- Worst-case: O(n).
- Average-case: O(n).
- Space complexity: O(n) for the output list.
- Why this approach? A running accumulator avoids recomputing sums, keeping time linear.
- Could it be optimized? No; every element must be processed at least once.
"""
# -------------------------
# TEST CASES FOR ALL PROBLEMS
# -------------------------

if __name__ == "__main__":
    print("---- Problem 1 Tests ----")
    print(most_frequent([1, 3, 2, 3, 4, 1, 3]))   # 3
    print(most_frequent([5, 5, 5]))               # 5
    print(most_frequent([]))                      # None

    print("\n---- Problem 2 Tests ----")
    print(remove_duplicates([4, 5, 4, 6, 5, 7]))  # [4, 5, 6, 7]
    print(remove_duplicates([]))                  # []
    print(remove_duplicates([1, 1, 1]))           # [1]

    print("\n---- Problem 3 Tests ----")
    print(find_pairs([1, 2, 3, 4], 5))            # [(1,4), (2,3)]
    print(find_pairs([10, 20, 30], 100))          # []
    print(find_pairs([], 5))                      # []

    print("\n---- Problem 4 Tests ----")
    print(add_n_items(6))                         # Should show resize messages

    print("\n---- Problem 5 Tests ----")
    print(running_total([1, 2, 3, 4]))            # [1, 3, 6, 10]
    print(running_total([]))                      # []
    print(running_total([5]))                     # [5]