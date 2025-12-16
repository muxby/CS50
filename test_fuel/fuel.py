
def convert(fraction: str) -> int:
    """Convert X/Y -> rounded percentage (0-100).  Raises on error."""
    try:
        num, den = fraction.split("/")
        x, y = int(num), int(den)
    except ValueError:
        raise ValueError("invalid literal")

    if y == 0:
        raise ZeroDivisionError("division by zero")
    if x > y or x < 0:
        raise ValueError("x greater than y or negative")

    return round(x / y * 100)


def gauge(percentage: int) -> str:
    """Return E, F, or Z% string."""
    if percentage <= 1:
        return "E"
    if percentage >= 99:
        return "F"
    return f"{percentage}%"


def main():
    while True:
        try:
            pct = convert(input("Fraction: "))
            break
        except (ValueError, ZeroDivisionError):
            pass
    print(gauge(pct))


if __name__ == "__main__":
    main()
