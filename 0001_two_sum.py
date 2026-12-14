# 0001. Two Sum
# Difficulty: Easy
# Tags: Array, Brute Force, Enumeration, Hash Table, Dictionary

# Approach 1: Brute Force
# Time Complexity: O(n^2)
# Space Complexity: O(1)
# 1748 ms

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]

# Approach 2: Hash Table
# Time Complexity: O(n)
# Space Complexity: O(n)
# 1 ms

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        find = {}
        for i in range(len(nums)):
            b = target - nums[i]  # complement
            if b not in find:
                find[nums[i]] = i  # store the number and its index
            else:
                return[i, find[b]]

# use additional memory to reduce the number of operations
        
