# 0217. Contains Duplicate
# Difficulty: Easy
# Tags: Array, Hashing, Set

# Approach 0: Brute Force
# a = [] TLE -- O(n)

# Approach 1: Hashing
# Time Complexity: O(n)
# Space Complexity: O(n)
# Runtime: 19 ms

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        a = set()
        for i in nums:
            if i in a:
                return True
            a.add(i)
        return False


# Approach 2: Hashing - Deduplication
# Time Complexity: O(n)
# Space Complexity: O(n)
# Runtime: 9 ms

class Solution2:
    def containsDuplicate(self, nums: list[int]) -> bool:
        a = set(nums)
        if len(a) == len(nums):
            return False
        return True

# Learning Notes: Set
# Properties: Unordered, Unique, Mutable, No indexing
# Membership testing: O(1) on average

# set()
# set(nums)
# a = {1, 2, 3}
# a.add(x)
# a.update(nums) (add multiple elements)
# a.remove(x) (raise an error if absent)
# a.discard(x) (no error if absent)
