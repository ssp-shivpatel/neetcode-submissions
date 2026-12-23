# Input
    # Two non-empty strings, may not be equal length
# Output
    # A combined string that alternates letters between both words
# Implementation
    # Runtime: O(m + n), m and n = # of chrs in each str
    # Space: O(m + n), where m + n  = # of chrs in both strs

    # Use two pointers, one on each word
    # Iterate through each string, stopping when pointer is out of bounds for BOTH
    # strings
        # Add chr from each word to output at index of iteration by moving
        # pointers each iteration
        # Stop adding from one string if all its chrs are added

class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        p1 = p2 = 0
        res = ""

        while p1 < len(word1) or p2 < len(word2):
            if p1 < len(word1):
                res += word1[p1]
                p1 += 1
            
            if p2 < len(word2):
                res += word2[p2]
                p2 += 1
        
        return res
        