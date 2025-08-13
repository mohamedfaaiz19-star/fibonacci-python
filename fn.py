
n_terms = int(input("Enter the number of Fibonacci terms: "))


a = 0
b = 1

print("Fibonacci sequence:")

for _ in range(n_terms):
    print(a, end=" ")   
    a, b = b, a + b     
