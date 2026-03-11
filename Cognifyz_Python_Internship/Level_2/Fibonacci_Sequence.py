#Intern Name: Chinni Yugsndhar
#Task: Fibonacci sequence
F = int(input("Enter limit: "))

a, b = 0, 1
while a <= F:
    print(a, end=" ")
    a, b = b, a + b
