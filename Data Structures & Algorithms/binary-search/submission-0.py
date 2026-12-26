class Solution:
    def search(self, nums: List[int], target: int) -> int:
        def binarySearch(low: int, high: int) -> int:
            if low > high:
                return -1
            
            mid = low + (high-low) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                return binarySearch(low, mid-1)
            elif nums[mid] < target:
                return binarySearch(mid+1, high)
        return binarySearch(0, len(nums) - 1)