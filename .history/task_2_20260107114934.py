#  Detect Cycle Without Extra Space 
def find_cycle(ls):
    slow = 0
    fast = 0
    
    try:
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
    
    except IndexError:
        return "Invalid input: element points outside list"


ls = [1, 3, 0, 4, 2]
print(find_cycle(ls))
