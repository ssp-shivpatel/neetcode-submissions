class Solution:
    def simplifyPath(self, path: str) -> str:
        #  Inputs
            # A string representing an absolute path

        # Output
            # Parse input string into a simplified canonical path
            # following the rules

        # Edge cases
            # Root directory (just /), no other directories end in /
            # Previous of root is root

        # Implementation
            # Runtime: O(n) -- each input being a directory in the path
            # Space: O(n) -- stack

            # Use a stack (list representation) to store simplified path
            # Break input string into a list of strings using slashes as delimiters
                # First / and consecutive /'s turn into empty strings, 
                # ignore these
                # Push current directory onto simplified path
                # If current string is "..", pop top of stack instead of pushing
                    # Unless stack is empty, then do nothing
                # If current string is ".", do nothing
            # Since stack is a list, we can iterate from beginning (bottom) to end,
            # (top) combining "/" and strings from stack
            # to obtain final output
                # If stack is empty, return "/"

        stack = []
        directories = path[1:].split("/")

        for d in range(len(directories)):
            if stack and directories[d] == "..":
                stack.pop()
            elif directories[d] and directories[d] != "." and directories[d] != "..":
                stack.append(directories[d])
        
        # Old Return
        # res = ""
        # for i in range(len(stack)):
        #     res += "/" + stack[i]

        # if res == "":
        #     return "/"
        # return res

        # Simplified from Solution
        return "/" + "/".join(stack)

            


        