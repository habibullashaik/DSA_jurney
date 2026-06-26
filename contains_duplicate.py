"""
LeetCode 217 - Contains Duplicate
Pattern: Hash Map (frequency / existence check)

Approach:
Use a set to track numbers we've already seen.
If a number reappears, we've found a duplicate.

Why a set, not a dict here?
We only care WHETHER a number repeats, not how many times
or where -> so existence-check is enough, no need to store counts or indices.
"""

def contains_duplicate(nums):
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False


print(contains_duplicate([1, 2, 3, 1]))   # True
print(contains_duplicate([1, 2, 3, 4]))   # False
