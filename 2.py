# Check if last digit is 4
n = int(input("Enter a number: "))
while n != 0:
    last = n % 10
    if last == 4:
        print("Last digit is 4")
    else:
        print("Last digit is not 4")
    break