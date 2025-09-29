"""
password_stars.py
"""

MIN_LENGTH = 5


def main():
    """Main program."""
    password = get_password()
    print_stars(password)


def print_stars(password):
    """Print password."""
    print("*" * len(password))


def get_password():
    """Get and check password."""
    password = input("Password: ")
    while len(password) < MIN_LENGTH:
        print(f"Password must be at least {MIN_LENGTH}")
        password = input("Password: ")
    return password


main()
