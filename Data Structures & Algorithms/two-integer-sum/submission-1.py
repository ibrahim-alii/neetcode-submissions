class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # odd + odd = even
        # even + even = even
        # even + odd = odd
        # if 1st number odd/even, 2 possibilites (odd, even)
        hashmap = {}
        for i, n in enumerate(nums):
            diff = target - n
            if diff in hashmap:
                return [hashmap[diff], i]
            hashmap[n] = i
        return []