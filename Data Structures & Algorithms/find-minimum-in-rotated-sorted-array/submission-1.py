class Solution:
    def findMin(self, nums: List[int]) -> int:
        res = []
        l, r = 0, len(nums) - 1
        while l < r:
            if nums[l] < nums[l + 1]:
                l += 1
                print(l)
            else:
                res = nums[l+1:]
                print(res)
                return res[0]
        return nums[0]
        