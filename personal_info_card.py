# Personal Information Card Program

# Taking user inputs
full_name = input("Enter your full name: ")
age = int(input("Enter your age: "))
dob = input("Enter your date of birth (DD-MM-YYYY): ")
email = input("Enter your email: ")
phone = input("Enter your phone number: ")
address = input("Enter your address: ")
occupation = input("Enter your occupation: ")

# String operations
name_upper = full_name.upper()
email_lower = email.lower()

# Birth year calculation
birth_year = int(dob.split("-")[2])

# Age category
if age < 13:
    age_category = "Child"
elif age < 18:
    age_category = "Teen"
elif age < 60:
    age_category = "Adult"
else:
    age_category = "Senior"

# Voting eligibility
can_vote = "Yes" if age >= 18 else "No"

# Display formatted card
print("\n" + "=" * 40)
print("        PERSONAL INFORMATION CARD")
print("=" * 40)

print(f"Name           : {name_upper}")
print(f"Age            : {age}")
print(f"Age Category   : {age_category}")
print(f"Date of Birth  : {dob}")
print(f"Birth Year     : {birth_year}")
print(f"Can Vote       : {can_vote}")
print(f"Email          : {email_lower}")
print(f"Phone Number   : {phone}")
print(f"Address        : {address}")
print(f"Occupation     : {occupation}")

print("=" * 40)