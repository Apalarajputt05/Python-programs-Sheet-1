# Valid triangle check
a = int(input("Enter A: "))
b = int(input("Enter B: "))
c = int(input("Enter C: "))
while True:
    if a+b+c == 180:
        print("Valid Triangle")
    else:
        print("Not Valid")
    break