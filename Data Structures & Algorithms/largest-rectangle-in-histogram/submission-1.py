# Implementation after looking at solution:
    # We want to find the maximum area rect that we can make with each bar
    # Use a stack to store indices of each bar, so we can track how far
    # a rect starting at each bar can extend
    # Use a var to track max area

    # Iterate through each bar (i.e list of heights)
        # If this bar's height is less than top of stack:
            # Top of stack cannot extend to this bar
            # Thus, a larger rect can't be made with the previous bar,
            # so we can calculate its area via width = curr index - top index 
            # and height = top's height
            # Save this as max area if it's greater than the curr max area
            # Pop off top bar, repeat for each top < curr bar's height

            # Make sure to save index of this bar as start of curr rect!
            # This is because the curr bar is smaller and thus can extend
            # backwards to larger rect we're popping
            # Since stack is in monotonic ascending order, we can guarantee
            # at the end of this loop that it will be extended back
            # as far as possible
        # Push start index of curr rect onto stack, assoc. with height of curr bar

    # Iterate through remaining elements in stack
        # These represent rectangles that extend to end of histogram
        # Thus, calculate top rect's area by width = # of bars - top index
        # and height = top's height
        # Save this as max area if it's greater than the curr max area
        # Pop off top and continue until stack is empty
    
    # Now that we all considered all possible rects, we can return max area found!


class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        max_area = 0

        for i in range(len(heights)):
            start_rect = i
            while stack and heights[i] < stack[-1][1]:
                start_rect = stack[-1][0]
                width = i - stack[-1][0]
                max_area = max(max_area, stack[-1][1] * width)
                stack.pop()
            
            stack.append((start_rect, heights[i]))
        
        while stack:
            width = len(heights) - stack[-1][0]
            max_area = max(max_area, width * stack[-1][1])
            stack.pop()
        
        return max_area




############### Old Notes #############
# Input
        # An array of heights of vertical bars
    # Output
        # The size of the largest rectangle that can be created from
        # these bars

        # A single bar counts as its own rectangle
        # Rectangles must consist of adjacent bars of same height
            # Can consider pieces of larger bars
    # Edge Cases
        # Single bar is the largest rectangle

    # Implementation
        # Matrix
            # Time: O(n^2 * 2^b) -- where n is # of bars, 2^b is bitsize that
            # fits max height

            # Space: O(n^2 * 2^b)-- where n is # of bars, 2^b is bitsize that
            # fits max height

            # Represent all squares in a matrix with # rows = largest height
            # and # cols = len(heights)
            # Mark existing squares as 1, other squares as 0
            
            # Set max rect size = 0.
            # Iterate through each bar.
                # Starting from the bottom, go up as far as you can until you
                # hit 0 or end of col. Amt of moves = height of potential rect.
                    # Initialize height as 1, unless bar has height of 0.
                    # In that case, skip this bar.

                # Initial width = 1 (curr bar).
                # Go to the right until you hit a 0 or end of row.
                # Jump back to initial position, and go left until you hit a 0
                # or beginning of row.
                # Width += total amount of movements.

                # If height * width > max rect size, update the latter.
            
            # Return max rect size.

        # Recursive (works, but exceeds time limit)
            # Time: O(n^2) -- Up to three different recursive traversals
            # for each element
            # Space: O(n) -- only uses list

            # Only use the list of heights, rather than directly encoding sqs.
            # Implement a recursive function that returns rectangle sizes.
            # Starting at first bar... (init curr height to first bar's height)
                # If curr bar is out of bounds, return 0.
                # If curr bar has a height of 0, return
                # max size of rectangles starting at next bar.
                

                # If bar height is greater than curr height, return max of:
                    # Size of rectangle starting at this bar 
                    # Height * width (size of curr rect)
                    # Size of curr rectangle cont. into next bar

                # If bar height is smaller than curr height, shrink height down
                # to this bar's height.
            
                # Return the max of:
                    # Height * width (size of curr rect)
                    # Size of curr rectangle cont. into next bar


        # def largestRectSize(b, w, h):
        #     if b >= len(heights):
        #         return 0
        #     if heights[b] == 0:
        #         if(b + 1 < len(heights)):
        #             return largestRectSize(b + 1, 1, heights[b + 1])
        #         return 0
            
        #     if heights[b] > h:
        #         currOrContinue = max(h*w, largestRectSize(b + 1, w + 1, h))
        #         return max(largestRectSize(b, 1, heights[b]), currOrContinue)

        #     if heights[b] < h:
        #         h = heights[b]
            
        #     return max(h*w, largestRectSize(b + 1, w + 1, h))
        
        # return largestRectSize(0, 1, heights[0])




        