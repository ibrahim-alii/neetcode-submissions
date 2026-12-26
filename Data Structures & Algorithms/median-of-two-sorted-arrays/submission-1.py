class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        combined_array = nums1 + nums2
        combined_array.sort()
        l, r = 0, len(combined_array) - 1
        median = 0
        mid1 = l + ((r - l)//2)
        if len(combined_array) % 2 == 0:
            mid2 = mid1 + 1
            median = (combined_array[mid1] + combined_array[mid2]) / 2
        else:
            median = combined_array[mid1]
        return median
