class Solution:
    # When cars arrive at same position with different speeds, they must drive  
    # together at the same speed (min speed of cars in fleet)

    # All have same destination (target)
    # All cars go straight at integer speeds and start at integer positions
    # Inputs
        # Arrays containing init positions and speeds of every car
    # Edge Cases
        # Car that catches up to fleet at destination is considered as part of that
        # fleet
        #
        # A faster car may risk passing another car in the middle of the slower car's
        # trajectory, rather than end. 
            # It's impossible in this case for the faster car to stop at a position
            # behind the slower car.

            # Therefore, we can assume that if a car's position is greater than
            # the ending position of a car initally in front of it, that this
            # faster car must join the slower car's fleet.
        #
        # One car = a single fleet
    # Outputs
        # Amount of fleets with different position/speed that will get to destination
    # Implementation
        # My Original Idea (Brute Force):
        # Runtime: O(n^2)
        # Space: O(n) -- O(1) additional space

        # Sort the positions list from largest (closest to target) to smallest
            # When sorting, make sure to align parallel speed array with new
            # positions

        # Repeat simulating an hour passing until all cars reach the target.
        # Increment each position, starting from closest to target to farthest 
        # from target for every hour.
        # If car reaches target (pos >= target), it is part of a fleet.
            # Increment starting index of iteration to exclude this car.
            # If the previous car (closer to target) reaches the destination and
            # is SLOWER than curr car, they're part of same fleet.
                # Thus, only increment fleets in this case if curr car is slower.
        # How do we know when cars pass each other?
            # Curr car's end position <= next car's end position
            # In this case, set next car's position+speed to same as curr car
            # Will have to check entire array each iteration...

        # New Idea (Calculate Destination Time)
        # Runtime: O(n log n) -- need to sort
        # Space: O(n) -- stack + hash map

        # Intialize a stack to be used as a monotonic decreasing stack.
            # Thought of this later: we only care about the top value,
            # so we don't need a stack!
        # Initialize # of fleets to 1 (always will be at least 1 car).
        # Create a hash map mapping init positions to speeds
            # Works since init positions are unique
        # Sort the positions list from largest (closest to target) to smallest
        # For every car/position:
            # Calculate time for car to reach target ((target-init_pos)/speed).
            # If stack's empty or time <= top of stack, push time onto stack.
            # Otherwise, pop items off stack and increment # of unique fleets.
        # Return # of unique fleets.

    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = 1
        speeds_map = {}

        for i in range(len(position)):
            speeds_map[position[i]] = speed[i]
        
        position.sort(reverse=True)
        print(position)

        top = (target - position[0]) / speeds_map[position[0]]
        for i in range(1, len(position)):
            time = (target - position[i]) / speeds_map[position[i]]

            if time > top:
                top = time
                fleets += 1
            
        return fleets

        



        