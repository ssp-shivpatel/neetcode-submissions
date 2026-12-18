# Input
    # A list of non-decreasing integers (adj #s are same or ascending)
    # A "target" integer
# Output
    # A list of TWO indices whose corresponding values in input list add up
    # to target, assuming array is 1-indexed
    # index1 < index2
# Implementation 
    # Two Pointer (Brute Force)
        # Runtime: O(n^2) -- scan all values at most n times in input array
            # Worst case: Second-to-last element + last element
        # Add. Space: O(1)
        # Initialize res list
        # Initalize first pointer to first index
        
        # While first pointer < len(numbers):
            # Intialize second pointer to first pointer + 1
            # While second pointer < len(numbers):
                # Place indices into res list (+1 both) 
                # if sum of their values = target
                # Return res list
        # Return res list
    
    # Hash Map
        # Runtime: O(n) -- at most, iterate through each element twice
        # Add. Space: O(n) -- hash map

        # Pass through array once, map values to their indices
        # Iterate through array again (i = curr index)
            # If hash map contains target - numbers[i] as a key, that means
            # the index that value is mapped to is index2 since array is in 
            # ascending order
            # We shouldn't hit a point where target - numbers[i] < numbers[i]
            # because there is always one unique solution
            # Return list: [i, map[target - numbers[i]]]
        # Return empty list for compilation

    # Two Pointer (One Pass)
        # Runtime: O(n) - will only look at each element once
        # Add. Space: O(1)

        # Initialize left pointer at first index
        # Initialize right pointer at last index
        # While left pointer < right pointer:
            # Calculate diff = target - numbers[left] - numbers[right]
            # If diff = 0, these numbers add to target. Return these indices.
            # If diff < 0: move right pointer to left by 1.
            # If diff > 0: move left pointer to right by 1.
        # Return empty array (should not happen since there's always 1 solution).
    

class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers) - 1

        while left < right:
            diff = target - numbers[left] - numbers[right]
            
            if diff == 0:
                return [left + 1, right + 1]
            elif diff > 0:
                left += 1
            elif diff < 0:
                right -= 1
        
        return []






