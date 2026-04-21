a = 0.7
b = 0.4

def fuzzy_and(a, b):
    return min(a, b)

def fuzzy_or(a, b):
    return max(a, b)

def fuzzy_not(a):
    return 1 - a

print("Value of A:", a)
print("Value of B:", b)

print("A AND B:", fuzzy_and(a, b))
print("A OR B:", fuzzy_or(a, b))
print("NOT A:", fuzzy_not(a))
print("NOT B:", fuzzy_not(b))