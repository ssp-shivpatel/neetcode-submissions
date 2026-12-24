# Implementation
    # Add characters of string onto stack until we encounter a ]
    # Upon ], pop off characters until we encounter a [
    # Pop off the numbers before the [
    # The popped off characters needs to be repeated the number amount of times
        # Use a loop to append these repeated characters back onto stack
        # so their decoded form can be returned and repeated (if nested) as neeeded
    # Finally, return all characters from stack (this is our decoded string!)

    # Runtime: O(n + L), where n is # of input chrs and L is output size
    # Add. Space: O(L), where L is output size (we need to store repeated chrs)

class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        
        for i in range(len(s)):
            if s[i] == "]":
                popped = []

                while stack[-1] != "[":
                    popped.append(stack.pop())
                
                stack.pop() # Pop off [
                repeat = 0
                power = 1

                while stack and stack[-1].isnumeric():
                    repeat += (int(stack.pop()) * power)
                    power *= 10
                
                for j in range(repeat):
                    for k in range(len(popped) - 1, -1, -1):
                        stack.append(popped[k])
            else:
                stack.append(s[i])
        
        return "".join(stack)

        