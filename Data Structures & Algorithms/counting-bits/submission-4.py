class Solution:
    def countBits(self, n: int) -> List[int]:
        res = []
        for i in range(0, n+1):
            bin_i = bin(i)[2:]
            count = 0
            for j in bin_i:
                if j == "1":
                    count += 1
            res.append(count)
        return res
        