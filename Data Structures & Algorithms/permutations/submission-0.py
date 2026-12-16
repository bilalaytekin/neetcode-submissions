class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        permutations = []
        def process(i, permutation):
            nonlocal permutations

            if i == len(nums):
                permutations.append(permutation)
                return

            for j in range(len(permutation)+1):
                process(i + 1, permutation[0:j] + [nums[i]] + permutation[j:])        
        
        process(1, [nums[0]])
        return permutations