#!/usr/bin/env python3

def greet(name):
    """Return a greeting message."""
    return f"Hello, {name}!"


def add(a, b):
    """Add two numbers."""
    return a + b


def main():
    """Run the application."""
    print(greet("World"))
    print("2 + 3 =", add(2, 3))


if __name__ == "__main__":
    main()
