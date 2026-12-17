class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        LIS_from = [1]*n
        max_LIS = 1
        for i in range(n-2, -1, -1):
            right = i+1
            for right in range(i+1, n):
                if nums[right] > nums[i]:
                    LIS_from[i] = max(
                        LIS_from[right] + 1,
                        LIS_from[i]
                    )
                max_LIS = max(LIS_from[i], max_LIS)
        return max_LIS