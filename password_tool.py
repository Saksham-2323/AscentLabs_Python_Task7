"""Password Strength Checker & Generator: rate a password, or generate a secure one."""

import secrets
import string

SYMBOLS = "!@#$%^&*()-_=+[]{}:;,.?"
CONFUSING_CHARACTERS = "O0oIl1|"

CHARACTER_SETS = {
    "lowercase": string.ascii_lowercase,
    "uppercase": string.ascii_uppercase,
    "digits": string.digits,
    "symbols": SYMBOLS,
}

MIN_LENGTH = 4
MAX_LENGTH = 64

# Scoring (a perfect score is 100: 20+ characters and all four character types).
MAX_SCORED_LENGTH = 20
POINTS_PER_CHARACTER = 2
POINTS_PER_TYPE = 15
REPEAT_PENALTY = 20
COMMON_PASSWORD_SCORE = 5

RATINGS = [(30, "Very weak"), (50, "Weak"), (70, "Fair"), (85, "Strong"), (101, "Very strong")]

COMMON_PASSWORDS = {
    "password", "password1", "123456", "12345678", "123456789", "qwerty", "qwerty123",
    "abc123", "letmein", "welcome", "admin", "iloveyou", "monkey", "dragon", "111111",
}

MISSING_TYPE_TIPS = {
    "lowercase": "Add some lowercase letters.",
    "uppercase": "Add some uppercase letters.",
    "digits": "Add some numbers.",
    "symbols": "Add some symbols like ! or #.",
}

MENU = """
=== Password Strength Checker & Generator ===
1. Check a password's strength
2. Generate a secure password
3. Quit
"""


# ---------- Checker functions (they return values, never print) ----------

def character_types_used(password):
    """Return the set of character types (lowercase, uppercase, digits, symbols) in a password."""
    used = set()
    for character in password:
        if character.islower():
            used.add("lowercase")
        elif character.isupper():
            used.add("uppercase")
        elif character.isdigit():
            used.add("digits")
        else:
            used.add("symbols")
    return used


def is_common_password(password):
    return password.lower() in COMMON_PASSWORDS


def has_many_repeats(password):
    """True if half or more of the characters are repeats, like 'aaaaaaaa'."""
    return len(set(password)) <= len(password) / 2


def score_password(password):
    """Return a strength score from 0 to 100 based on length and variety of characters."""
    if not password:
        return 0
    if is_common_password(password):
        return COMMON_PASSWORD_SCORE
    score = min(len(password), MAX_SCORED_LENGTH) * POINTS_PER_CHARACTER
    score += POINTS_PER_TYPE * len(character_types_used(password))
    if has_many_repeats(password):
        score -= REPEAT_PENALTY
    return max(0, min(100, score))


def rating_for_score(score):
    """Turn a numeric score into a word like 'Weak' or 'Strong'."""
    for limit, rating in RATINGS:
        if score < limit:
            return rating


def suggest_improvements(password):
    """Return a list of tips for making a password stronger."""
    tips = []
    if is_common_password(password):
        tips.append("This is a very common password. Choose something unique.")
    if len(password) < 12:
        tips.append("Make it at least 12 characters long.")
    missing = set(CHARACTER_SETS) - character_types_used(password)
    tips.extend(MISSING_TYPE_TIPS[name] for name in CHARACTER_SETS if name in missing)
    if has_many_repeats(password):
        tips.append("Avoid repeating the same characters.")
    return tips


# ---------- Generator function ----------

def generate_password(length, chosen_types, exclude_confusing=False):
    """Return a random password of the given length that uses every chosen character type.

    Uses the secrets module, which is designed for security (unlike random).
    """
    if not MIN_LENGTH <= length <= MAX_LENGTH:
        raise ValueError(f"The length must be between {MIN_LENGTH} and {MAX_LENGTH}.")
    if not chosen_types:
        raise ValueError("Choose at least one type of character.")
    unknown = [name for name in chosen_types if name not in CHARACTER_SETS]
    if unknown:
        raise ValueError(f"Unknown character type: {unknown[0]}.")

    pools = []
    for name in chosen_types:
        pool = CHARACTER_SETS[name]
        if exclude_confusing:
            pool = "".join(c for c in pool if c not in CONFUSING_CHARACTERS)
        pools.append(pool)

    # One character from each chosen type guarantees every type appears.
    characters = [secrets.choice(pool) for pool in pools]
    all_characters = "".join(pools)
    characters += [secrets.choice(all_characters) for _ in range(length - len(characters))]
    secrets.SystemRandom().shuffle(characters)
    return "".join(characters)


# ---------- Input and display (the only place that talks to the user) ----------

def read_length():
    prompt = f"Password length ({MIN_LENGTH}-{MAX_LENGTH}, press Enter for 16): "
    while True:
        text = input(prompt).strip()
        if not text:
            return 16
        if text.isdigit() and MIN_LENGTH <= int(text) <= MAX_LENGTH:
            return int(text)
        print(f"Please enter a whole number from {MIN_LENGTH} to {MAX_LENGTH}.")


def read_yes_no(prompt, default):
    """Ask a yes/no question; pressing Enter gives the default."""
    hint = "Y/n" if default else "y/N"
    while True:
        text = input(f"{prompt} ({hint}): ").strip().lower()
        if not text:
            return default
        if text in ("y", "yes"):
            return True
        if text in ("n", "no"):
            return False
        print("Please answer y or n.")


def show_strength(password):
    score = score_password(password)
    print(f"Strength: {rating_for_score(score)} ({score}/100)")
    for tip in suggest_improvements(password):
        print(f"  - {tip}")


def handle_check():
    password = input("Password to check: ")
    if not password:
        print("Please type a password.")
        return
    show_strength(password)


def handle_generate():
    length = read_length()
    chosen_types = [
        name for name in CHARACTER_SETS if read_yes_no(f"Include {name}?", default=True)
    ]
    if not chosen_types:
        print("Please choose at least one type of character.")
        return
    exclude_confusing = read_yes_no("Exclude confusing characters (0/O, l/1/I)?", default=False)

    password = generate_password(length, chosen_types, exclude_confusing)
    print(f"\nYour password: {password}")
    show_strength(password)


def main():
    actions = {"1": handle_check, "2": handle_generate}
    while True:
        print(MENU)
        choice = input("Choose an option (1-3): ").strip()
        if choice == "3":
            print("Goodbye! Stay secure.")
            break
        action = actions.get(choice)
        if action is None:
            print("Please enter 1, 2 or 3.")
        else:
            action()


if __name__ == "__main__":
    main()
