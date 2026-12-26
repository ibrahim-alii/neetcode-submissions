class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        result = 0
        right = len(numbers) - 1
        left = 0
        found = False
        while not found:
            result = numbers[right] + numbers[left]
            print(result)
            if result == target:
                found = True
                return [left + 1, right + 1]
            if result > target:
                right -= 1
            else:
                left += 1
        