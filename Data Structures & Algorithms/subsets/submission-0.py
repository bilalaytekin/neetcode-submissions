class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        index = 0
        included = 0
        n = len(nums)
        subsets = [[] for _ in range(2**n)]
        for i in range(n):
            for j in range(2**n):
                if (j >> i) % 2:
                    subsets[j].append(nums[i])
        return subsets