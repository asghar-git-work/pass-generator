# Project Target

## Overall Goal

Build a simple, reliable, local-only password generator that:
1. Asks the user for a site name.
2. Generates a strong password (letters + digits + symbols).
3. Saves it to a file for later use.

## Specific Goals

1. **Strong passwords by default** — enforce mix of upper/lower/digits/symbols.
2. **Simple UX** — one command, minimal prompts.
3. **Local storage only** — no network, no cloud.
4. **Configurable length** — default 16, minimum 8, maximum 128.
5. **Cross-platform** — works on Windows, Linux, macOS.

## Success Criteria

- Generates a valid password 100% of the time.
- Saved file is readable and appendable.
- No external dependencies beyond the standard library (or `python-dotenv`).
- Runs in under 1 second.
