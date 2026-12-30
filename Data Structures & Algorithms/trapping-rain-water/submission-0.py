class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        prefix_max = [0] * n
        suffix_max = [0] * n
        water = 0

        # Calculate left max's
        max_seen = 0
        for i in range(n):
            prefix_max[i] = max_seen
            max_seen = max(max_seen, height[i])

        # Calculate right max's
        max_seen = 0
        for i in range(n - 1, -1, -1):
            suffix_max[i] = max_seen
            max_seen = max(max_seen, height[i])

        # Calculate trapped water for each position
        # based on its left and right max pillars
        for i in range(n):
            candidate = min(prefix_max[i], suffix_max[i]) - height[i]
            if candidate > 0:
                water += candidate

        return water