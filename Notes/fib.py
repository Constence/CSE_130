

# def fib(n):
#     fib = (n + 1) * [0]
#     fib[1] = 1

#     for n in range(2, n + 1):
#         fib[n] = fib[n - 1] + fib[n - 2]
#     return fib 

# def main(): 
#     n = 10 
#     print(fib(n))

# main() 

def fib_recursive(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fib_recursive(n - 1) + fib_recursive(n - 2)

def main():
    pass 
    
main() 