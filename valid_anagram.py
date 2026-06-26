"""
LeetCode 242 - Valid Anagram
Pattern: Hash Map (frequency count)

Approach:
Count character frequency in both strings and compare.
Two strings are anagrams only if every character appears
the same number of times in both.

Why frequency map here, not just a set?
Because order/count matters -> "aab" and "aba" are anagrams,
but "aab" and "abb" are NOT, even though both contain a's and b's.
A set alone would lose that count information.
"""

def is_anagram(s, t):
    if len(s) != len(t):
        return False

    count = {}

    for char in s:
        count[char] = count.get(char, 0) + 1

    for char in t:
        if char not in count:
            return False
        count[char] -= 1
        if count[char] < 0:
            return False

    return True


print(is_anagram("anagram", "nagaram"))  # True
print(is_anagram("rat", "car"))          # False
