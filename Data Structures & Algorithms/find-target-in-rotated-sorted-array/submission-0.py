class Solution:
    def findMinHelper(self, left, right):
        length = right - left
        if length < 10:
            return self.nums.index(min(self.nums[left:(right+1)]))
        first = left + length//3
        second = right - length//3
        if self.nums[first] > self.nums[second]:
            return self.findMinHelper(first, second)
        else:
            left_min = self.findMinHelper(left, first)
            right_min = self.findMinHelper(second, right)
            return left_min if self.nums[left_min] < self.nums[right_min] else right_min
    def search(self, nums: List[int], target: int) -> int:
        self.nums = nums
        n = len(nums)
        min_index = self.findMinHelper(0, n-1)
        nums = [nums[(i+min_index)%n] for i in range(n)]
        left, right = 0, n - 1
        while left <= right:
            print(left, right)
            middle = (left+right+1)//2
            if target < nums[middle]:
                right = middle - 1
            elif nums[middle] < target:
                left = middle + 1
            else:
                return (middle+min_index)%n
        return -1