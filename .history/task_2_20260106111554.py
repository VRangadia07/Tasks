def find_cycle(ls):
    n = len(ls)
    for v in ls:
        if v < 0 or v >= n:
            raise ValueError("Invalid input: index out of range")
        
        
    slow = 0
    fast = 0
    
    while True:
        slow = ls[slow]
        fast = ls[ls[fast]]
        if slow == fast:
            break
        
    slow = 0
    while slow != fast:
        slow = ls[slow]
        fast = ls[fast]
        
    return slow


ls = [1, 3, 4, 2]
print(find_cycle(ls))
