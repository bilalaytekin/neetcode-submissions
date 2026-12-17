class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        largest_product_from = [num for num in nums]
        largest_product = nums[-1]
        smallest_product_from = [num for num in nums]
        for i in range(n-2, -1, -1):
            largest_product_from[i] = max(
                nums[i],
                nums[i]*largest_product_from[i+1],
                nums[i]*smallest_product_from[i+1]
            )
            smallest_product_from[i] = min(
                nums[i],
                nums[i]*smallest_product_from[i+1],
                nums[i]*largest_product_from[i+1]
            )
            largest_product = max(
                nums[i],
                nums[i]*largest_product_from[i+1],
                nums[i]*smallest_product_from[i+1],
                largest_product
            )
        return largest_product