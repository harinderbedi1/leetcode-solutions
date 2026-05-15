"""
LeetCode #1 — Two Sum (Easy)

Given an array of integers `nums` and a target integer `target`,
return the indices of the two numbers such that they add up to target.

Constraints:
- Exactly one solution exists per test case
- Cannot use the same element twice
- Indices in any order

Example:
    nums = [2, 7, 11, 15], target = 9  ->  [0, 1]  (because 2 + 7 = 9)

Solved by ranjots25 — Day 1 of 144 (2026-05-14)
"""


class Solution:
    # Approach 1: Brute force — nested loops
    # Time:  O(n^2)
    # Space: O(1)
    # Submitted: 1725 ms, beats 22.71%
    def twoSum_brute(self, nums: list[int], target: int) -> list[int]:
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]

    # Approach 2: Hashmap — one pass
    # For each num, check if (target - num) was seen before. If yes -> match.
    # If no, record current num's index and move on.
    # Time:  O(n)
    # Space: O(n)  (the dict)
    # Submitted: 3 ms, beats 52.35%   (575x speedup vs brute)
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for i in range(len(nums)):
            num = nums[i]
            need = target - num
            if need in seen:
                return [seen[need], i]
            seen[num] = i


# Quick local sanity check (run with: python3 0001-two-sum.py)
if __name__ == "__main__":
    s = Solution()
    assert s.twoSum([2, 7, 11, 15], 9) == [0, 1]
    assert s.twoSum([3, 2, 4], 6) == [1, 2]
    assert s.twoSum([3, 3], 6) == [0, 1]
    assert s.twoSum([3, 5, 8, 1], 4) == [0, 3]   # the one your v1 crashed on
    print("All tests passed ✓")
