class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        hashmap = {}
        for i, char in enumerate(s):
            if char not in hashmap:
                hashmap[char] = [1, i]
            else:
                hashmap[char][0] += 1
                hashmap[char][1] = i
        # you keep adding to the substring, and for every new char, you go till the last index of that, ykwim.
        res = []
        end = 0
        count = 0
        for i, char in enumerate(s):
             count += 1
             end = max(end, hashmap[char][1])
             if i == end:
                res.append(count)
                count = 0
        return res
             

             
