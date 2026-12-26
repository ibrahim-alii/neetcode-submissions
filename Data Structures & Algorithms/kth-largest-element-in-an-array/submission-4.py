class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heapq.heapify(nums)
        res = []
        n = len(nums) - k
        while n > 0:
            x = heapq.heappop(nums)
            res.append(x)
            n -= 1
        
        
        return heapq.heappop(nums)