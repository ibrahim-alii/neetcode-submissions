class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        hashmap = {}
        for i, char in enumerate(s):
            hashmap[char] = i
        # you keep adding to the substring, and for every new char, you go till the last index of that, ykwim.
        res = []
        end = 0
        count = 0
        for i, char in enumerate(s):
             count += 1
             end = max(end, hashmap[char])
             if i == end:
                res.append(count)
                count = 0
        return res

# I FINALLY DID IT ALL ON MY OWN ON MY OWN
             

             
