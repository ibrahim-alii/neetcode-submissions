class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n
        prev = 2
        doublePrev = 1
        for i in range(2, n):
            cur = prev + doublePrev
            doublePrev = prev
            prev = cur
        return cur