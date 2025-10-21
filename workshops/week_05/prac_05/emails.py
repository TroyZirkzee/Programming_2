"""
Emails
Estimate: 25 minutes
Actual:   28 minutes
"""


def main():
    """Store emails and corresponding names in a dictionary"""
    email_to_names = {}
    email = input("Email: ").strip()
    while email != "":
        name = extract_name(email)
        confirm = input(f"Is your name {name}? (Y/N) ").strip().lower()
        if confirm not in ("", "y", "yes", "ye", "yeah", "yea"):
            name = input("Name: ").title().strip()
        email_to_names[email] = name
        email = input("Email: ").strip()
    print()
    for email, name in email_to_names.items():
        print(f"{name} ({email})")


def extract_name(email):
    """Extract name from provided email."""
    username = email.split('@')[0]
    parts = username.replace('.', ' ')
    name = "".join(parts).title()
    return name


main()
