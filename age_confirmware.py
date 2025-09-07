from datetime import datetime

def get_valid_birth_year():
    while True:
        try:
            birth_year = int(input("Enter your birth year: "))
            current_year = datetime.now().year
            if birth_year > current_year or birth_year < current_year - 120:  # Assuming max age of 120 years
                print("Please enter a valid birth year.")
            else:
                return birth_year
        except ValueError:
            print("Invalid input! Please enter a number.")

birth_year = get_valid_birth_year()
current_year = datetime.now().year
age = current_year - birth_year

print(f"You are {age} years old.")
 

