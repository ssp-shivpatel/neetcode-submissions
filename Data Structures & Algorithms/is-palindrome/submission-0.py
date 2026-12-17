class Solution:
    # Input
        # String of any ASCII character
    # Output
        # Boolean if string is palindrome
        # IGNORES non-alphanumeric characters and is case-insensitive
    # Edge Cases
        # Empty strings / strings made of only non-alphanumeric characters
        # are technically palindromes
    # Implementation
        # Two Pointers
            # Runtime: O(n) -- may scan all n characters of input
            # Extra Space: O(1) -- excludes input

            # Store indices of start and end of string
            # Iterate through each char in string forward and backward from these 
            # indices until they pass each other
                # If any of the pointers is pointing at a non-alphanumeric char,
                # move that pointer

                # If the pointer's characters are not equal to each other
                # (case insensitive), return false
            # Return true if pointers pass each other without being unequal 
            # beforehand

    def isPalindrome(self, s: str) -> bool:
        i = 0
        j = len(s) - 1

        while i < len(s) and j > 0 and i <= j:
            if not s[i].isalnum():
                i += 1
                continue
            if not s[j].isalnum():
                j -= 1
                continue
            
            if s[i].lower() != s[j].lower():
                return False
            
            i += 1
            j -= 1
        
        return True

                
        