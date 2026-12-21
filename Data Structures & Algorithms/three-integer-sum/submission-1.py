# Input
    # List of signed integers
    # Can always make a triplet, but may not sum up to 0
# Output
    # A unique set of lists of three integer VALUES each originating 
    # from input that sum up to 0
# Edge Cases
    # Empty output (no triplet sums up to 0)
# Implementation
    # Brute Force
        # Runtime: O(n^3)
        # Space: O(1)

        # For each number, check every other possible combo of numbers
        # with three nested loops
        # Only add triplet to list if not already existing (i.e make it
        # a set)
    
    # Reduce to Two Sum
        # Runtime: O(n^2)
        # Space: O(1)

        # Sort input array
        # Iterate through every number
            # Treat this number, a, as the first addend of the sum
            # If a = prev number, skip since we don't want a duplicate triplet

            # Initalize left pointer at a + 1
            # Initalize right pointer at end of array
            # While left < right:
                # Target is -a
                # If sum of these values = target, we found a triplet that adds to 0
                    # Append a list of these values to output and continue loop
                # Else if the sum > target, we need smaller values
                    # Thus, shift right pointer left
                # Else if the sum < target, we need bigger values
                    # Thus, shift left pointer right

            # We have not found a valid triplet, thus continue loop without adding
            # to output
        
        # Return output


    
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        output = []

        for i in range(0, len(nums) - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            
            left = i + 1
            right = len(nums) - 1

            while left < right:
                target = -nums[i]
                two_sum = nums[left] + nums[right]

                if two_sum == target:
                    output.append([nums[i], nums[left], nums[right]])
                    left += 1
                    while nums[left] == nums[left - 1] and left < right:
                        left += 1
                elif two_sum > target:
                    right -= 1
                else:
                    left += 1
        
        return output

    

                

