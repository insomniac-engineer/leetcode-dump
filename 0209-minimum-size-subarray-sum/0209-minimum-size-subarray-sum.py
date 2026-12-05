class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        # TC: O(N)
        # SC: O(1)
        l = 0
        s = 0
        min_len = float("inf")

        sum_sub = 0
        for r in range(len(nums)):
            sum_sub += nums[r]
            while sum_sub >= target:
                min_len = min(min_len, r - l + 1)
                sum_sub -= nums[l]
                l += 1
        return 0 if min_len == float("inf") else min_len