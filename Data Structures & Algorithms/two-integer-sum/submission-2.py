class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # you store each number in dictionary for every loop
        # and then you calculate difference
        # and then you check if any of those differences is == 0
        num_hashmap = {}
        for i in range(len(nums)):
            diff = target - nums[i] 
            if diff in num_hashmap:
                return [num_hashmap[diff], i]
            num_hashmap[nums[i]] = i
