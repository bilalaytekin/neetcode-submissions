class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)

        best = [0]*n
        best[n-1] = nums[n-1]
        if n == 1:
            return best[0]
        
        best[n - 2] = max(nums[n-1], nums[n-2])
        
        for i in range(n-3, -1, -1):
            best[i] = max(nums[i] + best[i+2], best[i+1])

        return best[0]