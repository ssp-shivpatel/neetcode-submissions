class StockSpanner:
    def __init__(self):
        self.prices = []
        self.spans = []

    # Inputs
        # Price of current stock at the current day
    # Output
        # Amount of consecutive days, starting from today and going backwards, where
        # the price is less than or equal to today's price
    # Edge cases
        # No previous day less than/equal to curr price: return 1 (today)
        # Can't go back beyond starting day, return
    # Implementation
        # Stack 
            # Runtime: O(2n) -- O(n^2) for n inputs
            # Space: O(2n)
            # Initialize count to 1.
            # While the top of the stack if less than or equal to curr price
            # and there are items in the stack:
                # Pop price and move to aux stack.
                # Increment count/span.
            # Push items from aux stack back to main stack.
            # Push current day's price onto stack.
            # Return count.
        # List (No Popping)
            # Runtime: O(n) -- O(n^2) for n inputs
            # Space: O(n)
            # Initialize count to 1.
            # Intialize pointer to end of list.
            # While price at pointer is less than or equal to curr price
            # and the pointer is at a valid index:
                # Decrement pointer.
                # Increment count/span.
            # Append curr price to end of list.
            # Return count.
        # Decreasing Monotonic Stack (from solution)
            # Runtime: O(n) -- O(n) for n inputs
            # Space: O(2n)

            # Maintain a stack of prices in decreasing order from top to bottom.
            # Maintain a parallel stack of spans for those prices.
            # Pop off any prices that are <= curr price as well as
            # their corresponding spans.
            # Pop and sum up the corresponding spans of any popped prices 
            # (0 if none), and add 1 to get the span of curr price
            # Push curr price and span onto stack
            # Return curr span

    def next(self, price: int) -> int:
        span = 1

        while self.prices and self.prices[-1] <= price:
            self.prices.pop()
            span += self.spans.pop()
        
        self.prices.append(price)
        self.spans.append(span)
        return span

    # def next(self, price: int) -> int:
    #     count = 1
    #     pointer = len(self.prices) - 1

    #     while pointer >= 0 and self.prices[pointer] <= price:
    #         pointer -= 1
    #         count += 1
        
    #     self.prices.append(price)
    #     return count


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)