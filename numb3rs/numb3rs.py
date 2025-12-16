import re
import sys

def main():
    print(validate(input("IPv4 Address: ")))

def validate(ip):
    # Regex checks for digit groups
    regex = r"^([0-9]+)\.([0-9]+)\.([0-9]+)\.([0-9]+)$"
    matches = re.search(regex, ip)
    if matches:
        for i in range(1, 5):
            part = matches.group(i)
            # Check range 0-255
            if not (0 <= int(part) <= 255):
                return False
            # Check for leading zeros (e.g., "01" is invalid, but "0" is valid)
            if len(part) > 1 and part.startswith("0"):
                return False
        return True
    return False

if __name__ == "__main__":
    main()
