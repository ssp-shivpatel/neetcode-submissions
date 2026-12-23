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

    # Alternatively, use one pointer since each pointer points at same index
    # for each word
    # Just don't add chr from a str if pointer is out of bounds

class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        i = 0
        res = []

        while i < len(word1) or i < len(word2):
            if i < len(word1):
                res.append(word1[i])
            
            if i < len(word2):
                res.append(word2[i])
            
            i += 1
        
        return "".join(res)
        