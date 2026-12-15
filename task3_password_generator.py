
import secrets
import string

def generate_password(length, use_upper, use_lower, use_digits, use_symbols):
    characters = ""
    password = []

    if use_upper:
        characters += string.ascii_uppercase
        password.append(secrets.choice(string.ascii_uppercase))

    if use_lower:
        characters += string.ascii_lowercase
        password.append(secrets.choice(string.ascii_lowercase))

    if use_digits:
        characters += string.digits
        password.append(secrets.choice(string.digits))

    if use_symbols:
        characters += string.punctuation
        password.append(secrets.choice(string.punctuation))

    if not characters:
        return None

    while len(password) < length:
        password.append(secrets.choice(characters))

    secrets.SystemRandom().shuffle(password)

    return ''.join(password)


def main():
    print("=" * 45)
    print("       🔐 PASSWORD GENERATOR 🔐")
    print("=" * 45)

    while True:
        try:
            length = int(input("\nEnter password length: "))

            if length < 4:
                print("Password must be at least 4 characters!")
                continue

            print("\nChoose character types:")
            use_upper = input("Include uppercase letters? (y/n): ").lower() == 'y'
            use_lower = input("Include lowercase letters? (y/n): ").lower() == 'y'
            use_digits = input("Include numbers? (y/n): ").lower() == 'y'
            use_symbols = input("Include symbols? (y/n): ").lower() == 'y'

            password = generate_password(
                length, use_upper, use_lower, use_digits, use_symbols
            )

            if password is None:
                print("\nPlease select at least one character type!")
                continue

            print("\n" + "=" * 45)
            print("Your generated password:")
            print(password)
            print("=" * 45)

            again = input("\nGenerate another password? (y/n): ").lower()

            if again != 'y':
                print("\nThank you for using Password Generator! 👋")
                break

        except ValueError:
            print("Please enter a valid number!")


if __name__ == "__main__":
    main()
