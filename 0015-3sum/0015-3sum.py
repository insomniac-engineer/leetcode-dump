class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        if len(nums) < 3: return []
        # nums = [-1,0,1,2,-1,-1]
        # sort the array
        # nums = [-1, -1, -1, 0, 1, 2]
        #         i.   j         z

        nums.sort()  # O(nlogn)
        nums_len = len(nums)

        i = 0
        j = 1
        z = nums_len - 1
        # [0, 1, 2]
        seen = set()
        while i < nums_len - 2:
            while j < z:
                if nums[i] + nums[j] + nums[z] == 0:
                    seen.add((nums[i], nums[j], nums[z]))
                    j += 1
                    z -= 1
                elif nums[i] + nums[j] + nums[z] < 0:
                    j += 1
                elif nums[i] + nums[j] + nums[z] > 0:
                    z -= 1
            i += 1
            j = i + 1
            z = nums_len - 1
        return [list(_) for _ in seen]