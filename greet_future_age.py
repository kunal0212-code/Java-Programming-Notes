def main() -> None:
    name = input("Please enter your name: ").strip()
    age_input = input("Please enter your age: ").strip()

    try:
        age = int(age_input)
    except ValueError:
        print("Error: Age must be a number (e.g., 25).")
        return

    future_age = age + 10
    print(f"Hello, {name}! In 10 years, you will be {future_age} years old.")


if __name__ == "__main__":
    main()