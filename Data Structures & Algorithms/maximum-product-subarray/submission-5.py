class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        largest_product_from = 1
        largest_product = nums[0]
        smallest_product_from = 1

        for num in nums:
            save = largest_product_from
            largest_product_from = max(
                num,
                num*largest_product_from,
                num*smallest_product_from
            )
            smallest_product_from = min(
                num,
                num*smallest_product_from,
                num*save
            )
            largest_product = max(
                largest_product_from,
                largest_product
            )

        return largest_product