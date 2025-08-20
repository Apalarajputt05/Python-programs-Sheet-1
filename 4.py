# Divisible by 7 or last digit 5
n = int(input("Enter a number: "))
i = 1
while i <= 1:
    if n % 7 == 0 or n % 10 == 5:
        print("Yes")
    else:
        print("No")
    i += 1