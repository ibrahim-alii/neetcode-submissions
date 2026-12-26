class Solution:
    def binarySearch(self, low: int, high: int, nums: List[int], target: int) -> int:
            if low > high:
                return -1
            
            mid = low + (high-low) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                return self.binarySearch(low, mid-1, nums, target)
            elif nums[mid] < target:
                return self.binarySearch(mid+1, high, nums, target)
        
    def search(self, nums: List[int], target: int) -> int:
        return self.binarySearch(0, len(nums) - 1, nums, target)
