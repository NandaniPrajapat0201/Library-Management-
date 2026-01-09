start = int(input("Enter start of range: "))
end = int(input("Enter end of range: "))
sum_primes = 0

for num in range(start, end + 1):
    if num > 1:
        for i in range(2, num):
            if num % i == 0:
                break
        else:
            sum_primes += num

print("Sum of prime numbers between", start, "and", end, "is:", sum_primes)
