n = 5

def fact(n):
    
    fact = 1
    i = 1
    while i <= n:
        fact *= i
        i += 1
    print(fact)

print(fact(5))