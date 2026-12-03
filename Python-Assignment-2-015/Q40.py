start = int(input("Enter start of range: "))
end = int(input("Enter end of range: "))
for n in range(max(start, 2), end + 1):
    is_prime = True
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            is_prime = False
            break
    if is_prime:
        print(n, end=" ")
print()
