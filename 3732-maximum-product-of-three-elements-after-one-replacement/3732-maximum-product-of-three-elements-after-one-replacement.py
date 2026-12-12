class Solution:
    def maxProduct(self, nums: List[int]) -> int: return abs(sorted(nums, key = lambda x: abs(x))[-1] * sorted(nums, key = lambda x: abs(x))[-2] * (10**5))