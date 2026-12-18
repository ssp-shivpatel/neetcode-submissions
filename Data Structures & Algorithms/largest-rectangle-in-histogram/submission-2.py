# Stack (Optimal)
    # Time: O(n)
    # Space: O(n)

    # Implementation
        # Intialize max area to 0

        # Create a monotonic increasing stack to store indices of bars whose rects
        # extend into each other

        # Iterate through every bar (including an extra bar of height 0)
            # While height of curr bar is smaller than top of stack:
                # Pop the top bar, as it cannot extend further
                # Calculate the area of its rect and update max area if greater
                    # Height = popped's height
                    # Width = (curr index - 1) - (new top + 1) + 1
                    # Note that we're calculating the area of the farthest
                    # rectangle the popped bar can achieve from ONLY extending to 
                    # the right, NOT left.

                    # If there is no new top (i.e. this is the final bar in stack),
                    # treat the index of the new top as -1 (i.e width = i)
            # Push indices that have greater or equal heights compared
            # to curr top of stack (prev rect can extend into this bar)
            # or if stack is empty
                           
        # Return max area
        
class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        max_area = 0
        stack = []

        for i in range(len(heights) + 1):
            while stack and (i == len(heights) or heights[i] < heights[stack[-1]]):
                popped = stack.pop()
                width = i
                if stack:
                    width = i - stack[-1] - 1 
                
                max_area = max(max_area, width * heights[popped])
            
            stack.append(i)
        
        return max_area
        