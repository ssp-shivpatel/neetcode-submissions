class StockSpanner:
    def __init__(self):
        self.dec_stack = []
        self.span_stack = []

    def next(self, price: int) -> int:
        span = 1

        while self.dec_stack and price >= self.dec_stack[-1]:
            self.dec_stack.pop()
            span += self.span_stack.pop()

        self.dec_stack.append(price)
        self.span_stack.append(span)
        return span
        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)