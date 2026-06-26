"""
LeetCode 1 - Two Sum
Pattern: Hash Map (value -> index)

Approach:
For each number, check if its complement (target - num)
has already been seen. If yes, we found our pair.
Store value -> index, NOT a frequency count.

--- Note to self (the mistake I made) ---
I first reached for a frequency map (value -> count), the same
pattern as Contains Duplicate / Valid Anagram. That pattern only
tells you IF or HOW MANY TIMES something exists.

Two Sum needs WHERE something exists, because the answer is a
pair of INDICES, not just a yes/no. That's why the hash map here
stores value -> index instead of value -> count.

Rule going forward:
- "Does X exist / how many times" -> frequency map
- "Where" / need to return positions or pairs -> index map
"""

def two_sum(nums, target):
    seen = {}  # value -> index

    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i

    return []  # no solution found

print(two_sum([2, 7, 11, 15], 9))  # [0, 1]
print(two_sum([3, 2, 4], 6))       # [1, 2]
