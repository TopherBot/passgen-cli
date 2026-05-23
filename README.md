# passgen‑cli

A **single‑file** CLI tool that creates random passwords.

## Features
- Choose password length (`-l` / `--length`).
- Toggle character groups:
  - `--no-lower` – omit lowercase letters
  - `--no-upper` – omit uppercase letters
  - `--no-digits` – omit digits
  - `--no-symbols` – omit punctuation symbols
- Returns the password on stdout, making it easy to pipe into other tools.
- Zero‑dependency, pure standard‑library Python (≥3.10).

## Installation (Poetry) 
```bash
poetry new passgen-cli --src
cd passgen-cli
# replace the generated src file with this one
mkdir -p src/passgen_cli
mv passgen_cli.py src/passgen_cli/__init__.py

# Add a console script entry point
poetry add --dev
# edit pyproject.toml →
#   [tool.poetry.scripts]
#   passgen = "passgen_cli:main"

poetry install
poetry run passgen --help
```

## Usage examples
```bash
# default (12 characters, all groups)
$ passgen
k$9%Yv2B!rDq

# 20‑character password without symbols
$ passgen -l 20 --no-symbols
G9mT5aB4eH2cU7w3QxY1

# pipe into clipboard (Linux/macOS)
$ passgen -l 16 | xclip -selection clipboard
```

## License
MIT – see the accompanying `LICENSE` file.
