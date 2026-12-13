class Solution:
    def reverseString(self, s: List[str]) -> None:
        # Input
            # Array of characters
        # Output
            # Array of characters in reverse order
        # Implementation
            # Two Pointers
            # Runtime: O(n)
            # Extra Memory: O(1)
            # Use a for loop and two pointers, one at start, one at end
            # Swap characters between pointers, and move inwards until they converge
        

        i = 0
        j = len(s) - 1
        while i < j:
            temp = s[i]
            s[i] = s[j]
            s[j] = temp
            i += 1
            j -= 1
        


        """
        Do not return anything, modify s in-place instead.
        """
        