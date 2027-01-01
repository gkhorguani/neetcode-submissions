class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        result = []

        # Sort the array first
        nums.sort()

        # Start from one number nums[i] and turn the problem 
        # into a standard two-pointer problem: 
        # finding two numbers after index i that sum to -nums[i]
        for i in range(n):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            l = i + 1
            r = n - 1
            sum_up_to = -nums[i]
            while r > l:
                candidate = nums[r] + nums[l]
                if candidate == sum_up_to:
                    result.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
                    while l < r and nums[r] == nums[r + 1]:
                        r -= 1
                elif candidate > sum_up_to:
                    r -= 1
                elif candidate < sum_up_to:
                    l += 1
                    

        return result