class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:

        stack = []
        maxArea = 0

        for i in range(len(heights)):
            start = i
            if stack:
                while stack and stack[-1][0] > heights[i]:
                    h, index = stack.pop()
                    currentArea = h * (i - index)
                    start = index
                    maxArea = max(currentArea, maxArea)
            stack.append((heights[i], start))
        

        for height, index in stack:
            currentArea = height * (len(heights) - index)
            maxArea = max(currentArea, maxArea)
        
        return maxArea



        