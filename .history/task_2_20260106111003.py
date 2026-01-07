def find_cycle(ls):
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


ls = [1, 3, 1, 4, 2]
print(find_cycle(ls))
