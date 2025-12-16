# twttr.py
def shorten(word: str) -> str:
    """Return <word> without vowels A,E,I,O,U (any case)."""
    vowels = set("aeiouAEIOU")
    return "".join(ch for ch in word if ch not in vowels)
