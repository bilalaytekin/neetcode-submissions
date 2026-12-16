class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        combinations = []
        n = len(nums)
        def process(i, target, included):
            nonlocal combinations, n
            if i == n:
                return
            if target == 0:
                combinations.append(included)
                return
            if target >= nums[i]:
                process(i, target - nums[i], included + [nums[i]])
            process(i+1, target, included)

        process(0, target, [])
        return combinations