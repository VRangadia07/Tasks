# Write a Python function to find and return the missing number.
# Input:  [3, 4, 0, 1, 5]
# Output: 2

def find_num(ls):
    num = len(ls) 
    add = num * (num + 1) // 2
    full_add = sum(ls)
    return add - full_add


number = [0, 1, 2, 3, 5]
missing_number = find_num(number)
print("missing number: ",missing_number )