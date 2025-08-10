import math

def scientific_calculator():
    print("\n=== Scientific Calculator ===")
    print("Select operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Power (x^y)")
    print("6. Square Root (√x)")
    print("7. Logarithm (log base 10)")
    print("8. Sine (in degrees)")
    print("9. Cosine (in degrees)")
    print("10. Tangent (in degrees)")
    print("0. Exit")


    while True:
        choice = input("\nEnter choice (0-10): ")

        if choice == '0':
            print("Exiting calculator... Goodbye!")
            break

        if choice in ['1','2','3','4','5']:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if choice == '1':
                print("Result:", num1 + num2)
            elif choice == '2':
                print("Result:", num1 - num2)
            elif choice == '3':
                print("Result:", num1 * num2)
            elif choice == '4':
                if num2 != 0:
                    print("Result:", num1 / num2)
                else:
                    print("Error! Division by zero.")
            elif choice == '5':
                print("Result:", math.pow(num1, num2))

        elif choice in ['6','7','8','9','10']:
            num = float(input("Enter number: "))

            if choice == '6':
                if num >= 0:
                    print("Result:", math.sqrt(num))
                else:
                    print("Error! Cannot take square root of negative number.")
            elif choice == '7':
                if num > 0:
                    print("Result:", math.log10(num))
                else:
                    print("Error! Logarithm undefined for zero or negative numbers.")
            elif choice == '8':
                print("Result:", math.sin(num))
            elif choice == '9':
                print("Result:", math.cos(math.radians(num)))
            elif choice == '10':
                print("Result:", math.tan(math.radians(num)))
        else:
            print("Invalid choice! Please select a valid option.")
scientific_calculator()
