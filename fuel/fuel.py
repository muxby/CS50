def main():
    fraction = input("Fraction: ")
    try:
        percentage = convert(fraction)
        print(gauge(percentage))
    except (ValueError, ZeroDivisionError):
        main()

def convert(fraction):
    x_str, y_str = fraction.split("/")

    # Check for non-digits (handles negatives like -1)
    if not x_str.isdigit() or not y_str.isdigit():
        raise ValueError

    x = int(x_str)
    y = int(y_str)

    if y == 0:
        raise ZeroDivisionError
    if x > y:
        raise ValueError

    return round((x / y) * 100)

def gauge(percentage):
    if percentage <= 1:
        return "E"
    elif percentage >= 99:
        return "F"
    else:
        return f"{percentage}%"

if __name__ == "__main__":
    main()
