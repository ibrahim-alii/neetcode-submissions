class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l = 1
        r = len(numbers)
        res = []
        while l < r:
            total = numbers[l - 1] + numbers[r - 1]
            if total == target:
                res.append(l)
                res.append(r)
            if total > target:
                r -= 1
            else:
                l += 1
        return res