n = int(input("Enter a number: "))
sum = 0
product = 1
while n > 0:
    digit = n % 10
    sum += digit
    product *= digit
    n = n // 10
print("Difference:", product - sum)