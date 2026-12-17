class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums)%2 == 1:
            return False
        false_threads = set()
        def process(i, target):
            if target == 0:
                return True
            if i == len(nums) or (i, target) in false_threads:
                return False

            if nums[i] <= target:
                if process(i+1, target-nums[i]):
                    return True
            if process(i+1, target):
                return True
            
            false_threads.add((i, target))
            return False
        
        return process(0, sum(nums)/2)        