class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # best = lowest height * l - r
        l = 0
        r = len(heights) - 1
        best = 0
        while l < r:
            height = min(heights[l], heights[r])
            best = max(best, height*(r-l))
            if heights[l] < heights[r]:
                l = l + 1
            else: 
                r = r - 1

        return best