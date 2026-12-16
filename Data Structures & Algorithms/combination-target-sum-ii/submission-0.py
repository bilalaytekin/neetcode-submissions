class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        nums = sorted(candidates)
        combinations = []
        n = len(nums)
        def process(i, target, included):
            nonlocal combinations, n
            if target == 0:
                combinations.append(included)
                return
            if i == n:
                return
            j = i
            while j < n and nums[j] == nums[i]:
                j += 1
            process(j, target, included)
            if target >= nums[i]:
                process(i+1, target - nums[i], included + [nums[i]])

        process(0, target, [])
        return combinations