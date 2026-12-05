class Solution:
    def findMinHelper(self, left, right):
        length = right - left
        if length < 10:
            return min(self.nums[left:(right+1)])
        first = left + length//3
        second = right - length//3
        if self.nums[first] > self.nums[second]:
            return self.findMinHelper(first, second)
        else:
            return min(self.findMinHelper(left, first), self.findMinHelper(second, right))
    def findMin(self, nums: List[int]) -> int:
        self.nums = nums
        return self.findMinHelper(0, len(nums)-1)
        