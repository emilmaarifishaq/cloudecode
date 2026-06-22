"""A tiny greeting utility."""
import sys


def greet(name):
    """Return a friendly greeting for the given name.

    Falls back to "there" when the name is empty or whitespace only.
    """
    name = name.strip()
    if not name:
        name = "there"
    return f"Hello, {name}!"


if __name__ == "__main__":
    who = sys.argv[1] if len(sys.argv) > 1 else "World"
    print(greet(who))
