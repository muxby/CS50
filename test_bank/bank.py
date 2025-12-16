
def value(greeting: str) -> int:
    """Return 0 if greeting starts with 'hello', 20 if starts with 'h', else 100."""
    g = greeting.strip().lower()
    if g.startswith("hello"):
        return 0
    elif g[0] == "h":
        return 20
    else:
        return 100


def main():
    g = input("Greeting: ")
    print(f"${value(g)}")


if __name__ == "__main__":
    main()
