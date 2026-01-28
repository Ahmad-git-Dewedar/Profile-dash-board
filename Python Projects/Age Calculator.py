from datetime import date

print("=== Accurate Age Calculator ===")

year = int(input("Enter birth year: "))
month = int(input("Enter birth month (1-12): "))
day = int(input("Enter birth day (1-31): "))

today = date.today()
age = today.year - year

if (today.month, today.day) < (month, day):
    age -= 1

print(f"You are {age} years old.")
