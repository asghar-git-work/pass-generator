# Requirements

## Functional Requirements

| ID | Title | Description |
|----|-------|-------------|
| FR-01 | Ask site name | Prompt user for the site name (e.g. `github.com`). |
| FR-02 | Ask length | Prompt for password length (default 16, min 8, max 128). |
| FR-03 | Generate password | Use `secrets` module to create a secure random password. |
| FR-04 | Character classes | Include uppercase, lowercase, digits, symbols (configurable). |
| FR-05 | Save to file | Append `site: password` to `passwords.txt`. |
| FR-06 | Show result | Print the generated password to the terminal. |
| FR-07 | Timestamp | Record the creation time in the file. |

## Non-Functional Requirements

| ID | Title | Description |
|----|-------|-------------|
| NFR-01 | Security | Use `secrets`, not `random`. |
| NFR-02 | Portability | Runs on Python 3.9+ on any OS. |
| NFR-03 | Simplicity | No database, no server. Just a script. |
| NFR-04 | Maintainability | Modular code (`generator.py` separate from `app.py`). |
| NFR-05 | Documentation | README + full docs in this repo. |

