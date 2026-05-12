

# Program to print Fibonacci sequence with loop count

n = int(input("Enter count: "))

a, b = 0, 1
#a = 0
#b = 1

if n <= 0:
    print("Please enter a positive integer.")
else:
    print("Loop\tFibonacci")        #\t  adds spacing tab for better formatting, Prints header Loop (iteration) and Fib (value)
    for i in range(1, n + 1):       # A loop that runs n times. Starts at 1 and ends at n
        print(i, "\t", a)           #\t  adds spacing tab for better formatting. Prints i (current loop) and a (current Fib number)
        a, b = b, a + b             # updates Fib values
