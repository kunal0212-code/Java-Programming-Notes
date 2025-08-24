name = input("Enter your name: ").strip()

age_input = input("Enter your age: ").strip()
try:
    age = int(age_input)
except ValueError:
    print("Error: Age must be a number.")
    raise SystemExit(1)

future_age = age + 10
print(f"Hello, {name}! In 10 years, you will be {future_age} years old.")