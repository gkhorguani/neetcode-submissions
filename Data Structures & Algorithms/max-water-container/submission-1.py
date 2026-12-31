class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_area = 0
        n = len(heights) - 1
        i = 0

        while i <= n:
            candidate = (n - i) * min(heights[i], heights[n])
            max_area = max(max_area, candidate)
            if heights[i] < heights[n]:
                i += 1
            else:
                n -= 1

        return max_area