class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        res=0
        for z in nums:
            res^=z
        return res