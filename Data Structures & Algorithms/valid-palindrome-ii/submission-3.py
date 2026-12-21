 # Input
    # A non-empty string made up of only lowercase letters
# Output
    # Bool if string can be made a palindrome by deleting 0 or 1 chars
# Edge Cases
    # Already a palindrome without removal
# Implementations
    # Brute Force
        # Specify an index to skip (-1 initially to check full string)
        # For every possible index:
            # For every char:
                # Use two pointers to check if letters when reading forward and 
                # backward are equal
                # Skip specified index (move pointer across it) if reached
        
        # Runtime: O(n^2)
        # Space: O(1)
    
    # Two Pointer
        # Rather than skipping every char, only skip if we mismatch pointers
        # Thus, for every pair of chars:
            # If characters match, move both pointers
            # If characters mismatch and we haven't already skipped a char:
                # Move left pointer right, if match, track skipped and keep going.
                # Else, move left pointer back,
                # move right pointer left, if match, track skipped and cont.
                # If both mismatch, then it's impossible to form a palindrome.

        # PROBLEM: A match after skipping a character does not always mean that
        # specific character must be skipped. It may be the other side's character.
        # How do we know which one to skip?
        
        # Runtime: O(n)
        # Space: O(1)

class Solution:
    def validPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1
        tried_skipping_right = False
        left_before_skipped = -1
        right_before_skipped = -1

        while left < right:
            if s[left] == s[right]:
                left += 1
                right -= 1
                continue
            
            # If we already tried skipping left char before,
            # try skipping right char at place we skipped instead
            elif left_before_skipped > -1 and not tried_skipping_right:
                left = left_before_skipped
                right = right_before_skipped - 1

                if left < right:
                    if s[left] == s[right]:
                        tried_skipping_right = True
                        left += 1
                        right -= 1
                        continue
                    return False
                else:
                    return True

            # First, try skipping left char
            elif left_before_skipped < 0:
                left_before_skipped = left
                right_before_skipped = right

                left += 1
                continue

            # If already tried skipping left and right, we can't form a palindrome 
            return False 

        return True
            




       