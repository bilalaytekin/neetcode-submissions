class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        while left < right:
            middle = (left+right+1)//2
            if nums[middle] <= target:
                left = middle
            elif nums[middle] > target:
                right = middle-1
        return left
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        row = self.search([matrix[i][0] for i in range(m)], target)
        if row != -1:
            column = self.search(matrix[row], target)
            return matrix[row][column] == target
        return False
        