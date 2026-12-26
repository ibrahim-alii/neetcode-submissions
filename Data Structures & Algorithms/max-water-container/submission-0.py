class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_amount = 0
        for i, a in enumerate(heights):
            for j, b in enumerate(heights):
                if a > b:
                    possible_max = b * (j-i)
                elif a <= b:
                    possible_max = a * (j-i)
                if possible_max > max_amount:
                    max_amount = possible_max
        return max_amount