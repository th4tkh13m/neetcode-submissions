class Solution:
    def trap(self, height: List[int]) -> int:
        # Water is bounded by the lower bar out of left and right
        # Current water height at bar = min(left bar, right bar) - current bar
        water = 0
        left = 0
        right = len(height) - 1
        left_max, right_max = height[left], height[right]
        while left < right:
            # We start to traverse:
            # If height left < height right:
            # Move left inward, update max left and computer water
            if height[left] < height[right]:
                left_max = max(left_max, height[left])
                water += (left_max- height[left])
                left += 1
            else:
                right_max = max(right_max, height[right])
                water += ( right_max- height[right])
                right -= 1
        return water