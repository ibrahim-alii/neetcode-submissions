class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.kval = k
        self.nums = []
        for num in nums:
            self.nums.append(num)
    
    def add(self, val: int) -> int:
        self.nums.append(val)
        self.nums.sort()

        return self.nums[len(self.nums) - self.kval]
        
