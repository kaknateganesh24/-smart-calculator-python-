def addition(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    return a / b if b != 0 else "Zero division is not possible"

history = []

while True:
    print("\nChoose an operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("0. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 0:
        print("\nExiting calculator... Goodbye!")
        break

    a = int(input("Enter the first number: "))
    b = int(input("Enter the second number: "))

    if choice == 1:
        result = addition(a, b)
        print("The addition is:", result)
        history.append(("addition", a, b))
    elif choice == 2:
        result = subtraction(a, b)
        print("The subtraction is:", result)
        history.append(("subtraction", a, b))
    elif choice == 3:
        result = multiplication(a, b)
        print("The multiplication is:", result)
        history.append(("multiplication", a, b))
    elif choice == 4:
        result = division(a, b)
        print("The division is:", result)
        history.append(("division", a, b))
    else:
        print("Invalid choice! Please enter 0–4.")

    cont = input("Do you want to continue? (y/n): ")
    if cont.lower() != 'y':
        break

print("\nHistory of calculations:")
for h in history:
    print(h)
