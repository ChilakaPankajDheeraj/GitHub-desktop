def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a/b
a=int(input("Enter first number: "))
b=int(input("Enter second number: "))
choice=input("Enter operation (+, -, *, /): ")

if choice == '+':
    print(add(a,b))
elif choice == '-':
    print(sub(a,b))
elif choice == '*':
    print(mul(a,b))
elif choice == '/':
    print(div(a,b))
else:
    print("Invalid operation.")