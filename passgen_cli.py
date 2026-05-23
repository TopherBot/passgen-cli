#!/usr/bin/env python3
"""passgen_cli – tiny password generator.

The module is deliberately tiny: a single file, no external dependencies, and a
clear entry point (`main`). It can be installed as a console script with Poetry
or run directly via `python -m passgen_cli`.
"""

import argparse
import secrets
import string
from typing import List


def build_charset(no_lower: bool, no_upper: bool, no_digits: bool, no_symbols: bool) -> str:
    """Return a string containing the allowed characters.

    Parameters
    ----------
    no_lower: bool
        Exclude ``abcdefghijklmnopqrstuvwxyz`` when ``True``.
    no_upper: bool
        Exclude ``ABCDEFGHIJKLMNOPQRSTUVWXYZ`` when ``True``.
    no_digits: bool
        Exclude ``0123456789`` when ``True``.
    no_symbols: bool
        Exclude punctuation symbols from ``string.punctuation`` when ``True``.
    """
    charset: List[str] = []
    if not no_lower:
        charset.append(string.ascii_lowercase)
    if not no_upper:
        charset.append(string.ascii_uppercase)
    if not no_digits:
        charset.append(string.digits)
    if not no_symbols:
        charset.append(string.punctuation)

    if not charset:
        raise ValueError("At least one character group must be enabled.")
    return "".join(charset)


def generate_password(length: int, charset: str) -> str:
    """Return a cryptographically‑secure random password.

    ``secrets.choice`` is used instead of ``random.choice`` to avoid predictable
    output.
    """
    return "".join(secrets.choice(charset) for _ in range(length))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="passgen",
        description="Generate a random password with configurable length and character sets.",
    )
    parser.add_argument(
        "-l",
        "--length",
        type=int,
        default=12,
        help="Length of the generated password (default: 12)",
    )
    parser.add_argument("--no-lower", action="store_true", help="Exclude lowercase letters")
    parser.add_argument("--no-upper", action="store_true", help="Exclude uppercase letters")
    parser.add_argument("--no-digits", action="store_true", help="Exclude digits")
    parser.add_argument("--no-symbols", action="store_true", help="Exclude punctuation symbols")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    try:
        charset = build_charset(args.no_lower, args.no_upper, args.no_digits, args.no_symbols)
    except ValueError as exc:
        parser = build_parser()
        parser.error(str(exc))
        return
    pwd = generate_password(args.length, charset)
    print(pwd)


if __name__ == "__main__":
    main()
