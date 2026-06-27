from collections import defaultdict

def topKFrequent(nums, k):
    """
    LeetCode 347 - Top K Frequent Elements

    Pattern:
        Hash Map + Bucket Sort

    Intuition:
        1. Count the frequency of every number.
        2. Create buckets where the index represents the frequency.
        3. Place each number into its corresponding frequency bucket.
        4. Traverse the buckets from highest frequency to lowest
           until we collect k elements.

    Why Bucket Sort?
        The maximum possible frequency of any element is len(nums),
        so we can directly use the frequency as the bucket index.
        This avoids sorting and gives an O(n) solution.

    Time Complexity:
        O(n)

    Space Complexity:
        O(n)

    Example:
        nums = [1,1,1,2,2,3]
        k = 2

        Frequency Map:
            {
                1: 3,
                2: 2,
                3: 1
            }

        Buckets:
            Index(Frequency)

            0 -> []
            1 -> [3]
            2 -> [2]
            3 -> [1]

        Traverse from right to left:
            [1] -> [2]

        Output:
            [1,2]
    """

    # Step 1: Count the frequency of each number
    frequency = {}
    for num in nums:
        frequency[num] = frequency.get(num, 0) + 1

    # Step 2: Create buckets.
    # Index = frequency
    # Value = list of numbers having that frequency
    bucket = [[] for _ in range(len(nums) + 1)]

    # Step 3: Place every number into its frequency bucket
    for num, freq in frequency.items():
        bucket[freq].append(num)

    # Step 4: Collect the top k frequent elements
    result = []

    # Traverse from highest possible frequency
    for freq in range(len(bucket) - 1, 0, -1):

        # Add every number present in this bucket
        for num in bucket[freq]:
            result.append(num)

            # Stop once we have k elements
            if len(result) == k:
                return result

    return result


# Example
nums = [1, 2, 2, 3, 3]
k = 3

print(topKFrequent(nums, k))