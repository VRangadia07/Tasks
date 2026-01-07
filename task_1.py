# Custom Iterator Without Using yield
class Fibonacci:
    def __init__(self, n):
        self.n = n
        self.i = 0
        self.a = 0
        self.b = 1
        
    
    def __iter__(self):
        return self
    
    
    def __next__(self):
        if self.i >= self.n:
            raise StopIteration
        
        value = self.a
        self.a, self.b = self.b, self.a + self.b
        self.i += 1
        return value
    


fib = Fibonacci(8)

for num in fib:
    print(num, end=" ")

        
        
        