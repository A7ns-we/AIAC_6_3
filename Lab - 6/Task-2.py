def print_multiples_for(n):
    print(f"First 10 multiples of {n} using for loop:")
    for i in range(1, 11):
        print(n * i)

n = int(input("Enter a number: "))
print_multiples_for(n)


