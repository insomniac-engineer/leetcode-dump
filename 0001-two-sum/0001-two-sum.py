class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # TC: O(N)
        # SC: O(1)
        val_index = dict()

        for idx, i in enumerate(nums):
            if target - i in val_index:
                return [idx, val_index[target - i ]]
            val_index[i] = idx
        return []
        