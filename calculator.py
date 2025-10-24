def calculator():
    while True:
        print("\nSelect operation: 1.Add 2.Subtract 3.Multiply 4.Divide 5.Modulus 6.Exit")
        choice = input("Enter choice (1/2/3/4/5/6): ")

        if choice == '6':
            print("Exiting...")
            break
        
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            if choice == '1': print(f"the result of {num1} + {num2} = {num1 + num2}")
            elif choice == '2': print(f"Result: {num1 - num2}")
            elif choice == '3': print(f"Result: {num1 * num2}")
            elif choice == '4': print(f"Result: {num1 / num2}" if num2 != 0 else "Error! Division by zero.")
            elif choice == '5': print(f"Result: {num1 % num2}" if num2 != 0 else "Error! Modulo by zero.")
            else: print("Invalid choice!")
        except ValueError:
            print("Invalid input! Please enter numeric values.")

calculator()
