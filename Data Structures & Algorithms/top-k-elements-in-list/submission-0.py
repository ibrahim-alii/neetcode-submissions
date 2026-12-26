class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}
        result = [[] for i in range(len(nums) + 1)]
        print(result)
        for num in nums:
            hashmap[num] = 1 + hashmap.get(num, 0)
        for key, value in hashmap.items():
            result[value].append(key)
        output = []
        for i in range(len(result) - 1, 0, -1):
            for num in result[i]:
                output.append(num)
                if len(output) == k:
                    return output
        
            