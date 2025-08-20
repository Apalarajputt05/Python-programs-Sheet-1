# Divisible by 5 and 11
n = int(input("Enter a number: "))
while True:
    if n % 5 == 0 and n % 11 == 0:
        print("Divisible by both 5 and 11")
    else:
        print("Not divisible by both")
    break