class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()

        def backtrack(i, curr):
            if i >= len(nums):
                if curr not in res:
                    res.append(curr.copy())
                return
            
            curr.append(nums[i])
            backtrack(i + 1, curr)

            curr.pop()
            backtrack(i + 1, curr)

        backtrack(0, [])
        return res