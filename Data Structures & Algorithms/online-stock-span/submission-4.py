class StockSpanner:
    #define stack.
    def __init__(self):
    #intialise the stack.
        self.stack = []

    def next(self, price: int) -> int:
        #initalize count to 1. 
        count = 1
        #while the stack isn't empty and price >= stack.peek.
        while self.stack and price >= self.stack[-1][0]:
          #get the top count of stack and remove it
          _, prev_span = self.stack.pop()
          #create array entry of [price,count].
          count += prev_span
          #add it to the stack.
        #return the stack.peek() + count.
        self.stack.append((price,count))
        return count
    

# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)