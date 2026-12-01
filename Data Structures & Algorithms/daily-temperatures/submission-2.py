class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # Input
            # Array of positive temperatures, at most 100
        # Output
            # Array where for each day, it stores the # of days that must pass
            # until we get to a warmer temperature from curr temperature
        # Edge Cases
            # Set elem in output to 0 if no warmer days after (ex. end of arr)
            # All days, same temp, or descending order: everything is 0
            # Ascending order: everything is 1
        # Implementation
            # Stack
            # Runtime: O(n)
            
            # Initalize output as temperaturs-sized zero arr
            # Create a stack to store temps + stack to store indices of temps
                # These will store temps that haven't been assigned a days until
                # warmer count yet
            # Iterate through the arr
                # While curr temp is warmer:
                    # Pop off both stacks, curr index - top index gives the temp
                    # for the # of days until warmer temp for temperatures[top_index]
                # Add curr temp to stack
            # Return output

            # output = [0 for x in temperatures]
            # temps_stack = []
            # index_stack = []

            # for i in range(len(temperatures)):
            #     while temps_stack and temperatures[i] > temps_stack[-1]:
            #         temps_stack.pop()
            #         index = index_stack.pop()
            #         output[index] = i - index
                
            #     temps_stack.append(temperatures[i])
            #     index_stack.append(i)
                
            
            # return output
        # Implementation
            # Dynamic Programming
            # Runtime: O(n)
            # Space: O(n)

            # Initialize result array to all zeros
            # Each elem in result can be used to find location of the next warmest
            # day
            # Therefore, we can iterate backwards from array (curr element = i-th)
                # Look at the next element (j = i + 1)
                # While j-th element is colder than i-th element and within range
                    # Check the elements warmer than the j-th element to see
                    # if they're warmer than the i-th elem by jumping (j = j +
                    # res[j])
                # If j-th element is warmer and within range, set res[i] to j - i
            # Return result

            res = [0] * len(temperatures)
            for i in range(len(temperatures) - 1, -1, -1):
                j = i + 1

                while j < len(temperatures) and temperatures[j] <= temperatures[i]:
                    if res[j] == 0:
                        break
                    j = j + res[j]

                if j < len(temperatures) and temperatures[j] > temperatures[i]:
                    res[i] = j - i
            
            return res
                
            

