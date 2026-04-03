def fib_series(n):
    n1,n2=0,1
    count=0
    while count<n:
        print(n1)
        nx=n1+n2
        n1=n2
        n2=nx
        count=count+1

n=int(input("Enter the number of terms:"))

if n <= 0:
    print("Enter a positive number")
elif n==1:
    print("Sum of Fibonachi numbers:")
    fib_series(n)
else:
    print("Fibonachi series:")
    fib_series(n)