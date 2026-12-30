# AscentLabs_Python_Task7: Password Strength Checker & Generator

A command-line tool that rates how strong a password is, and generates a secure random password to your requirements.

## Features

- **Strength checker:** rates a password from its length, lowercase letters, uppercase letters, numbers and symbols, and gives tips on how to improve it
- **Generator:** creates a random password with the length and character types you choose, and always includes at least one character of every type you picked
- Both the checker and the generator handle bad input, such as an empty password, an invalid length or no character types chosen
- **Level-ups:**
  - A numeric strength score out of 100, as well as a rating from "Very weak" to "Very strong"
  - An option to exclude confusing characters (`0`/`O`, `l`/`1`/`I`) when generating
- **My own extras:**
  - Tips that tell you exactly what to add to strengthen a password
  - Very common passwords (like `password`) and heavily repeated characters are marked down
  - Each generated password is run through the checker so you can see its strength straight away

## How the score works

- Up to 40 points for length (2 points per character, up to 20 characters)
- 15 points for each type of character used (lowercase, uppercase, numbers, symbols)
- Points are taken off for heavy repeats, and a very common password gets a score of 5

| Score | Rating |
|---|---|
| 0-29 | Very weak |
| 30-49 | Weak |
| 50-69 | Fair |
| 70-84 | Strong |
| 85-100 | Very strong |

## How to run

You need Python 3.8 or newer. No extra packages are required.

```bash
git clone https://github.com/Saksham-2323/AscentLabs_Python_Task7.git
cd AscentLabs_Python_Task7
python password_tool.py
```

On some systems the command is `python3 password_tool.py`.

## Sample output

The generated password is random, so yours will be different every time.

```
=== Password Strength Checker & Generator ===
1. Check a password's strength
2. Generate a secure password
3. Quit

Choose an option (1-3): 1
Password to check: hellO@91
Strength: Strong (76/100)
  - Make it at least 12 characters long.

=== Password Strength Checker & Generator ===
1. Check a password's strength
2. Generate a secure password
3. Quit

Choose an option (1-3): 2
Password length (4-64, press Enter for 16): 19
Include lowercase? (Y/n): y
Include uppercase? (Y/n): y
Include digits? (Y/n): y
Include symbols? (Y/n): y
Exclude confusing characters (0/O, l/1/I)? (y/N): y

Your password: +z4ma2a)[WFbRZT)65!
Strength: Very strong (98/100)

=== Password Strength Checker & Generator ===
1. Check a password's strength
2. Generate a secure password
3. Quit

Choose an option (1-3): 3
Goodbye! Stay secure.
```

## Safety notes

- Passwords you type to be checked are visible on screen and are not saved anywhere. Don't type a real password you use, especially when recording a demo.
- Generated passwords use Python's `secrets` module, which is built for security. The normal `random` module is not suitable for passwords because its output can be predicted.

## How the code is organised

- The checker functions (`score_password`, `rating_for_score`, `suggest_improvements`) only return values.
- `generate_password` is a separate function that builds the password from the chosen character types.
- The input and display functions are the only ones that talk to the user.

## What I learned

Working with strings and character sets, using the `secrets` module for secure randomness, and designing the logic of a small but useful tool.
