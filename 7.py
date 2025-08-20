# Triangle type by angles
a = int(input("Enter angle A: "))
b = int(input("Enter angle B: "))
c = int(input("Enter angle C: "))
while True:
    if a+b+c == 180:
        if a == 90 or b == 90 or c == 90:
            print("Right Triangle")
        elif a > 90 or b > 90 or c > 90:
            print("Obtuse Triangle")
        else:
            print("Acute Triangle")
    else:
        print("Not a valid triangle")
    break