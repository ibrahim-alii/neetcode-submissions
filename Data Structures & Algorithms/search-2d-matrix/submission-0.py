class Solution: 
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l, r = 0, len(matrix) - 1
        while l <= r:
            print(l, r)
            mid = l + ((r - l)// 2)
            print(mid)
            if (target <= matrix[mid][-1]) and (target >= matrix[mid][0]):
                print("in middle array")
                if target in matrix[mid]:
                    return True
                else:
                    return False
            elif matrix[mid][-1] > target:
                r = mid - 1
                print('in upper array')
            elif matrix[mid][-1] < target:
                l = mid + 1
                print('in lower array')
        return False