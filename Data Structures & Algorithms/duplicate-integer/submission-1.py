class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        numbers_in_list = defaultdict(list)
        for num in nums:
            if num in numbers_in_list:
                return True
            else:
                numbers_in_list[num].append(num) 
        return False
