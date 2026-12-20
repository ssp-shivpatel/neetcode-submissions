class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        max_area = 0

        for i in range(len(heights) + 1):
            while stack and (i == len(heights) or heights[stack[-1]] > heights[i]):
                popped = stack.pop()
                width = i
                if stack:
                    width = i - stack[-1] - 1
                height = heights[popped]
                max_area = max(max_area, width * height)
            
            stack.append(i)
        
        return max_area
                