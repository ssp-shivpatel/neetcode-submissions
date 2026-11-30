class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
     # Inputs
        # A list of positive #'s representing asteriods going to right
        # and negative integers representing asteroids going to left
     # Outputs
        # A list containing surviving asteroids (all + or all - or empty)
     # Directions / Constraints
        # Right-moving and left-moving asteroids relatively next to each other
        # will collide, and remove the smaller asteroid (both if both are same size)

        # A left-moving asteroid at start will never collide, same as right at end
        # No zero-sized / unmoving asteroids
        # Don't worry about max or min int
        # Never empty list
     # Edge Cases
        # No collided asteroids (output same as input)
        # All asteroids collided (output empty)

    # Method
        # Iterate through asteroids, append each # to stack if positive
        # If we get to a - #, "collide" with top of stack
            # Pop off top if greater, continue collisions
            # If there's no more #'s in the stack, iterate to next asteroid
        # Return list
        
     # Runtime: O(n)
     # Space: O(n)
        stack = []
        for a in asteroids:
            survived = True
            while len(stack) > 0 and a < 0 and stack[-1] > 0:    
                if stack[-1] > -a:
                    survived = False
                    break
                elif stack[-1] == -a:
                    survived = False
                    stack.pop()
                    break
                else:
                    stack.pop()
            
            if survived:
                stack.append(a)
        return stack
                
    

