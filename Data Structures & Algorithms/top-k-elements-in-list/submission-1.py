class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}
        for num in nums:
            if num in hashmap:
                hashmap[num] += 1
            else:
                hashmap[num] = 1
        
        print(hashmap.values())

        res = []
        for i in range(k):
            highest = max(hashmap, key=hashmap.get)
            res.append(highest)
            del hashmap[highest]

        return res