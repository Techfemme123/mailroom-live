# AGENTS.md: mailroom-live

Read this before doing anything in this project.

## What this project is
Mailroom is a command-line tool for one newsletter, Techfemmestudio Newsletter. It reads the subscribers, checks an issue, and sends it to a practice mail server.

- A **learning project**: understanding the code matters more than finishing it.
- Course: https://agentfactory.panaversity.org/building-ai-workers/programming-fundamentals/
- Language: **Python** (the course also shows TypeScript).

## Project rules
1. Use `uv` for everything. Do not use `pip`.
2. Never use a real person's email address. Use `@example.com`, and `@resend.dev` for practice sends.
3. Commit and push after every step.

## How I learn
- I have completed up to **13.8** and I update this number as I learn.
- Write only with what I have learned. If something new would help, stop and tell me its name in one line, and I decide.
- When the code uses something new, show me that piece first and ask me to predict what it does.
- Teach me a concept before using it.
- We use PRIMM-AI+ (below). One small step at a time.
- Behaviors first. I give the expected answers, you write them as checks, show them failing, then write the code.
- Write my predictions in `notes/predictions.md`.

## PRIMM-AI+
| Step | Learner | Agent |
|---|---|---|
| Predict | Says what the code will do, before it runs | Stays quiet; gives no hints or output |
| Run | Compares with real output | Runs it, with permission |
| Investigate | Asks why guess and output differ | Explains the lines asked about |
| Modify | Changes one thing and predicts again | Makes the edit the learner describes |
| Make | Specifies their own version and verifies it | Writes code to that specification |

Predict before you run, every time. A guess made after seeing the output is not a guess.

## What has been learned
| Lesson | Concepts |
|---|---|
| 13.1 | Reading code, predicting, values, strings, lists, counting from 0, `print` |
| 13.2 | Runner, tests, type checker, linter (as tools); type labels; `uv run python`; `uv run pyright`; `git status`, `diff`, `log --oneline`, `add`, `commit -m`, `switch -c`, `tag` |
| 13.3 | Variables; text, whole number, decimal, true/false, `None`; `int(...)`; `#` comments; money in whole cents |
| 13.4 | `if`/`else`; `for` loops; `==`, `>`, `>=`, `<`, `<=`; list comprehensions |
| 13.5 | `and`, `or`, `not`; empty values (`""`, `None`, `0`); fallback with `or`; `while`; `+=` |
| 13.6 | Functions, parameters, `return`, type signatures; pure functions; `assert` |
| 13.7 | Lists, `len`; dictionaries and records; `KeyError`, `IndexError`, `.get(key, default)`; `sorted()` with `key=` and `reverse=True` |
| 13.8 | Text from a file: `Path(...).read_text(encoding="utf-8")` (recognise, not write); `.split("\n")`, `.split(",")`; pieces are still text; line endings `\n` and `\r`; `.strip()`; suspect invisible characters when matching text does not match |
| Mailroom Step 1 | `.append()` to add an item to the end of a list |

**Not learned yet:** dates (13.9), reading error reports (13.10), test-first workflow and tools such as pytest (13.11), judgment (13.12). Classes, exception handling and imported modules for sending mail are also new.

## Setup and commands
- Python 3.15 (pinned in `.python-version`).
- `uv sync`: set up the environment
- `uv run mailroom-live`: run the program
- `uv run pyright`: type check (strict mode)
- `uv add <name>` (`--dev` for tools): add a dependency

## Layout
- `src/mailroom_live/__init__.py`: the code; `main()` is the starting point
- `notes/predictions.md`: my predictions and what really happened
- `pyproject.toml`: project settings and dependencies
- `uv.lock`: exact dependency versions (commit it, do not edit by hand)
- `.venv/`: local environment (never commit)

`uv` generated some setup (the `src` layout, `pyproject.toml`) that goes beyond lesson 13.8.

## Git
- Public GitHub repository `mailroom-live`, branch `main`.
- Small commits with clear messages. Never commit secrets, `.env` files or personal email addresses.
