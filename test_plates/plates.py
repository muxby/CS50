
import string

def is_valid(s: str) -> bool:
    """Return True if s satisfies all vanity-plate rules."""
    if not 2 <= len(s) <= 6:
        return False
    if not s[:2].isalpha():
        return False
    if not all(ch in string.ascii_letters + string.digits for ch in s):
        return False

    seen_digit = False
    for ch in s:
        if ch.isdigit():
            if not seen_digit and ch == "0":
                return False
            seen_digit = True
        elif seen_digit:          # letter after digit
            return False
    return True


def main():
    plate = input("Plate: ")
    print("Valid" if is_valid(plate) else "Invalid")


if __name__ == "__main__":
    main()
