name = input("Enter your name: ")
age = int(input("Enter your age: "))

print("Hello", name)
print("You are", age, "years old.")

if age >= 18:
    print("You are an adult.")
else:
    print("You are a minor.")

year = 2026
birth_year = year - age

print("Your approximate birth year is:", birth_year)
print("Welcome to Python programming!")
