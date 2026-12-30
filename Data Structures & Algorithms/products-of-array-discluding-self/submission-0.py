class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)

        # Define prefix and suffix (left and right) product arrays
        prefix_product = [0] * n
        suffix_product = [0] * n

        # For each number, calculate left side product
        product_seen = 1
        for i in range(n):
            prefix_product[i] = product_seen
            product_seen *= nums[i]

        # For each number, calculate right side product
        product_seen = 1
        for i in range(n -1, -1, -1):
            suffix_product[i] = product_seen
            product_seen *= nums[i]

        # Multiply prefix and suffix products for each index and return
        # That gives a product of all elements except for nums[i]
        return [prefix_product[i] * suffix_product[i] for i in range(n)]