class Solution:        
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        subsets = []
        n = len(nums)
        def process(i, subset):
            nonlocal subsets, n
            if i == n:
                subsets.append(subset)
                return
            j = i
            while j < n and nums[j] == nums[i]:
                j += 1
            process(j, subset)
            process(i+1, subset + [nums[i]])

        process(0, [])
        return subsets