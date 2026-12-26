class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_amount = 0
        l, r = 0, len(heights) - 1
        while l < r:
            area = (r - l) * min(heights[l], heights[r])
            max_amount = max(area, max_amount)
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        return max_amount
            




        for i, a in enumerate(heights):
            for j, b in enumerate(heights):
                if a > b:
                    possible_max = b * (j-i)
                elif a <= b:
                    possible_max = a * (j-i)
                if possible_max > max_amount:
                    max_amount = possible_max
        return max_amount