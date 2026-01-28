import random

print("Hello! , Welcome to the Calculator, Lets Calculate Some things!")

while (True):

    first_num = int(input("Please Enter the first number: "))
    second_num = int(input("Please Enter the second number: "))
    operation = input("Please Enter the Operation You want to do: ").lower()

    if operation== "+":
        print(f"The Result is {first_num + second_num}")

    elif operation== "-":
        print(f"The Result is {first_num - second_num}")

    elif operation == "*":
        print(f"The Result is {first_num * second_num}")

    elif operation== "/":
        print(f"The Result is {first_num / second_num}")

    elif operation== "random":
        print(f"The Result is {random.randint(first_num, second_num)}")

    else:
        print("Error")