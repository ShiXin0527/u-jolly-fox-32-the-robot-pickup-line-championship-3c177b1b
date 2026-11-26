#!/usr/bin/env python3
"""Entry for make.fun bounty: The Robot Pickup Line Championship

A tiny one-liner joke program. Run it and it prints the joke.
"""

JOKE = "Are you a Wi-Fi signal? Because I'm feeling a strong connection. And also, I'm lost without you."


def tell_joke():
    """Return the one-line joke for this bounty."""
    return JOKE


def main():
    print(tell_joke())


if __name__ == "__main__":
    main()
