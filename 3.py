# Divisible by 3 and last digit 4
n= int(input("Enter a number: "))
i = 1
while i <= 1:
    if n % 3 == 0 and n % 10 == 4:
        print("Yes")
    else:
        print("No")
    i += 1