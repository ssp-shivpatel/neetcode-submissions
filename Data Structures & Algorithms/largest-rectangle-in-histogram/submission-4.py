# Another re-try, just for practice

# Input
    # Array of height for each bar
# Output
    # Max area obtained by extending rectangles between bars
# Edge Cases
    # Must work with zero-height bars
# Implementation
    # Use a montonic increasing stack to check whether rectangles have extended
    # as far right as they could, thus popping them off and calculate their area
    # Initalize max_area = 0

    # Iterate through each bar, including an extra bar of height 0
        # While stack non-empty and
        # curr height < top height, top rect can't extend further
            # Pop top rect, get its height
            # Calculate its width as curr - new top  - 1
                # This isolates the width to be the width IN BETWEEN
                # the new top/start and the curr bar/end

                # If there's no new top, the start boundary is off the histogram,
                # thus width = i
            # Update max_area if width * height > curr max_area
        # Append curr bar to stack
    # Return max_size
    

class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        max_area = 0
        stack = []

        for i in range(len(heights) + 1):
            while stack and (i == len(heights) or heights[stack[-1]] > heights[i]):
                height = heights[stack.pop()]
                width = i

                if stack:
                    width = i - stack[-1] - 1

                max_area = max(max_area, width * height)

            stack.append(i)
        
        return max_area


        