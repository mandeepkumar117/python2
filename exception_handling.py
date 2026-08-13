try:
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))

    result = a / b
    print(result)

except ValueError:
    print("Please valid integer enter karein")

except ZeroDivisionError:
    print("0 se divide nahi kar sakte")

else:
    print("Result:", result)

finally:
    print("Execution completed")