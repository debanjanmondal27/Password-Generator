import os
import secrets
import string

os.system("")

GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
CYAN = "\033[96m"
BOLD = "\033[1m"
RESET = "\033[0m"


def generate_password(length: int) -> str:
    uppercase = string.ascii_uppercase
    lowercase = string.ascii_lowercase
    digits = string.digits
    special = "!@#$%&*()_+-=[]{}|<>?"

    # Guarantee at least one character from each category for a strong password
    password_chars = [
        secrets.choice(uppercase),
        secrets.choice(lowercase),
        secrets.choice(digits),
        secrets.choice(special),
    ]

    all_chars = uppercase + lowercase + digits + special
    remaining = length - len(password_chars)
    password_chars.extend(secrets.choice(all_chars) for _ in range(remaining))

    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)


def get_valid_int(prompt: str, min_val: int, max_val: int, default: int = None) -> int:
    while True:
        raw = input(prompt).strip()
        if not raw and default is not None:
            return default
        if not raw.isdigit():
            print(f"{RED}Invalid input. Please enter a number.{RESET}")
            continue
        value = int(raw)
        if value < min_val or value > max_val:
            print(f"{RED}Please enter a number between {min_val} and {max_val}.{RESET}")
            continue
        return value


def main():
    print(f"{CYAN}{'=' * 45}")
    print("          PASSWORD GENERATOR")
    print(f"{'=' * 45}{RESET}")

    while True:
        length = get_valid_int(
            "Enter password length (8 to 64, default 12): ",
            min_val=8,
            max_val=64,
            default=12,
        )
        count = get_valid_int(
            "How many passwords to generate (1 to 20, default 1): ",
            min_val=1,
            max_val=20,
            default=1,
        )

        print(f"\n{YELLOW}--- Generated Strong Password(s) ---{RESET}")
        for idx in range(1, count + 1):
            pwd = generate_password(length)
            print(f"{BOLD}{idx:>2}.{RESET} {GREEN}{pwd}{RESET}")
        print("-" * 38)

        again = input("\nGenerate more passwords? (y/n): ").strip().lower()
        if again != "y":
            print("Exiting Password Generator.")
            break
        print()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram interrupted by user.")