from addition import add
from subtraction import subtract
from multiplication import multiply
from division import divide
while True:
    print("================================")
    print("        SIMPLE CALCULATOR")
    print("================================")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")
    choice = int(input("Enter your choice:"))
    if choice == 5:
        print("Thank you for using the calculator!")
        break
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    if choice == 1:
        print(f"Result: {add(a, b)}")
    elif choice == 2:
        print(f"Result: {subtract(a, b)}")
    elif choice == 3:
        print(f"Result: {multiply(a, b)}")
    elif choice == 4:
        print(f"Result: {divide(a, b)}")
    else:
        print("Invalid choice!")
    again = input("Do you want to continiu? (Y/N): ")
    if again.lower() !='y':
        print("thank you for using the calculator!")
        break