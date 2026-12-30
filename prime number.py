def prime_iterative(n):
    if n<2:
        return False
    for i in range(2,n):
        if n%i==0:
            return False
        
    return True
def prime_recursive(n,i=2):
    if n<2:
        return False
    if i*i>n:
        return True
    if n%i==0:
        return False
    return prime_recursive(n,i+1)
num=int(input("enter a number:"))

if prime_iterative(num):
    print("using iteration:prime number")
else:
    print("not a prime number") 
if prime_recursive(num):
    print("using recursion:prime number")
else:
    print("using recursion:not a prime number")
