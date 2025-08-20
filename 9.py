# Leap year
a = int(input("Enter year: "))
while True:
    if (a % 400 == 0) or (a % 4 == 0 and a % 100 != 0):
        print("Leap year")
    else:
        print("Not leap year")
    break