# LLM Lab 1 - Random Password Generator
#I used Chat GPT to create a random password generator. When hitting the run option in the ChatGPT webpage i recaived an error message but on VS code everything ran fine and I didn't need to edit the code. If I had to rephrase the promt, i would likely add a way to specify the amount of special characters, Number, and uppercase letters. In coding with AI, I didn't get the trial and error experience that solidifys the things learned in class, on the other hand it got quick results that i only needed to run twice to make sure they worked.


import secrets
import string

def generate_password():
    print("Welcome to the Random Password Generator!")

    # Ask the user for their desired password length
    length = int(input("How long would you like your password to be? "))

    # Ask which characters to include
    use_numbers = input("Include numbers? (yes/no): ").lower() == "yes"
    use_symbols = input("Include special characters? (yes/no): ").lower() == "yes"

    # Create the character pool
    characters = string.ascii_letters

    if use_numbers:
        characters += string.digits

    if use_symbols:
        characters += string.punctuation

    # Generate a random password
    password = ''.join(
        secrets.choice(characters) for _ in range(length)
    )

    # Display the password
    print("\nYour randomly generated password is:")
    print(password)

# Run the password generator
generate_password()
