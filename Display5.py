Num = int(input("Enter a number: "))

if(Num % 2 == 0):
    Str = "Even"
else:
    Str = "Odd"

print("Your number is:", Str)

a = int(input("Enter a number: "))
b = int(input("Enter a number: "))
c = int(input("Enter a number: "))

if(a>b and a>c):
    print(a)
elif(b>a and b>c):
    print(b)
else:
    print(c)

Num1 = int(input("Enter a number: "))

if(Num1 % 7 == 0):
    print("It is a multiple of 7")
else:
    print("It is not a multiple of 7")