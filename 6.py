# Max of 3 numbers
a = int(input("Enter A: "))
b = int(input("Enter B: "))
c = int(input("Enter C: "))
while True:
    if a >= b and a >= c:
        print("Max =", a)
    elif b >= a and b >= c:
        print("Max =", b)
    else:
        print("Max =", c)
    break