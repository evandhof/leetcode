# the trivial obvious solution is correct. 
# start at each end. Decreasing container width will only yield more volume if we increase height,
# so be greedy and keep the bar with the greater height. IDK how to properly prove this yields
# optimal result and none of the leetcode solutions actually prove it either.

# Need to increase container's height to get more volume, so decreasing its potential height 
# by keeping the smaller bar would clearly be wrong.

# each step, compare current endpoints and discard the shorter one

class Solution:
    def maxArea(self, height: List[int]) -> int:
        area = 0
        l = 0
        r = len(height) - 1

        while l < r:
            area = max(area, (r - l) * min(height[l], height[r]))

            if height[l] < height[r]:
                l += 1
            else:
                r -= 1

        return area
