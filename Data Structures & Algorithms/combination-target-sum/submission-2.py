class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        combinations = []
        n = len(nums)
        def process(i, target, included):
            nonlocal combinations, n
            if target == 0:
                combinations.append(included)
                return
            if i == n:
                return
            process(i+1, target, included)
            if target >= nums[i]:
                process(i, target - nums[i], included + [nums[i]])

        process(0, target, [])
        return combinations