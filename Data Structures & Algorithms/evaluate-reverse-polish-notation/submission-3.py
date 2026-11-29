class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # Stack
        # Runtime: O(n)
        # Space: O(n)

        # Iterate through tokens
            # Push pair of operands onto a stack
            # When you get to an operator, pop off the operands
            # Perform the operation on the operands
            # Push the result back onto stack to use as an operand for next operation
        # Remaining element in stack after final operation is final result

        stack = []
        for token in tokens:
            match token:
                case "+":
                    stack.append(stack.pop() + stack.pop())
                case "-":
                    stack.append(-stack.pop() + stack.pop())
                case "*":
                    stack.append(stack.pop() * stack.pop())
                case "/":
                    divisor = stack.pop()
                    dividend = stack.pop()

                    # Since we must truncate towards 0, floor divide if the result
                    # is + and ceiling divide if the result is -
                    # if (dividend // divisor < 0):
                    #     stack.append(-(-dividend // divisor))
                    # else:
                    #     stack.append(dividend // divisor)

                    # Or simply, do the division and truncate by converting to int
                    stack.append(int(dividend / divisor))
                case _:
                    stack.append(int(token))

        return stack.pop()