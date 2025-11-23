#!/usr/bin/env python3
import random
import string
import sys
from typing import List, Tuple

MAX_P = 10**9
MAX_T = 10**18

# sorting logic
def rank_char(c: str) -> int:
    """Ranking for S: digits < uppercase < lowercase.
    digits: 0-9
    uppercase: 10-35
    lowercase: 36-61
    """
    if "0" <= c <= "9":
        return ord(c) - ord("0")
    if "A" <= c <= "Z":
        return 10 + ord(c) - ord("A")
    # lowercase
    return 36 + ord(c) - ord("a")


def code_key(s: str) -> Tuple[int, ...]:
    return tuple(rank_char(c) for c in s)


def sort_items(items: List[Tuple[int, str, str, int]]) -> List[Tuple[int, str, str, int]]:
    """Apply the problem's sorting rules."""
    return sorted(
        items,
        key=lambda x: (x[0], x[1].lower(), code_key(x[2]), x[3]),
    )

'''
Example
Given items:
(0, "Paris", "9Z", 5)
(0, "paris", "9Z", 3)
(0, "Paris", "A0", 4)
Sorting:
All have priority 0 (tie)
All cities are "paris" (case-insensitive, tie)
Compare codes: code_key("9Z") = (9, 35) vs code_key("A0") = (10, 0)
(9, 35) < (10, 0), so "9Z" comes before "A0"
For same code "9Z", compare timestamps: 3 < 5
Result: (0, "paris", "9Z", 3), (0, "Paris", "9Z", 5), (0, "Paris", "A0", 4)
This implements the problem's sorting rules and is used to generate the expected output (.ans files) for test cases.
'''

# random data generation
def rand_city(rng: random.Random, min_len=1, max_len=12) -> str:
    L = rng.randint(min_len, max_len)
    letters = string.ascii_letters
    return "".join(rng.choice(letters) for _ in range(L))


def rand_code(rng: random.Random, min_len=1, max_len=15) -> str:
    chars = string.digits + string.ascii_letters
    L = rng.randint(min_len, max_len)
    return "".join(rng.choice(chars) for _ in range(L))


def add_unique(
    items: List[Tuple[int, str, str, int]],
    used_keys: set,
    p: int,
    city: str,
    code: str,
    t: int,
):
    key = (p, city.lower(), code, t)
    if key in used_keys:
        return False
    used_keys.add(key)
    items.append((p, city, code, t))
    return True

# edge cases
def add_edge_cases(items: List[Tuple[int, str, str, int]], used_keys: set):
    """Deterministic edge cases to stress comparators."""
    # From sample
    edge_samples = [
        (1, "London", "A0", 12),
        (0, "Paris", "9Z", 5),
        (0, "paris", "9Z", 3),
        (0, "Paris", "A0", 4),
        (1, "London", "9Z", 1),
        (1, "Tokyo", "7a", 8),
        (1, "Tokyo", "7a", 6),
    ]

    # Priority extremes and timestamps
    edge_samples += [
        (0, "A", "0", 0),
        (MAX_P, "Z", "z", MAX_T),
    ]

    # City case-insensitivity
    edge_samples += [
        (5, "paris", "Code1", 10),
        (5, "PARIS", "Code2", 11),
        (5, "PaRiS", "Code0", 9),
    ]

    # Code ordering: digits < upper < lower, plus prefix cases
    edge_samples += [
        (10, "City", "0", 1),
        (10, "City", "9", 2),
        (10, "City", "A", 3),
        (10, "City", "Z", 4),
        (10, "City", "a", 5),
        (10, "City", "z", 6),
        (11, "Town", "7", 1),
        (11, "Town", "7A", 2),
        (11, "Town", "7Aa", 3),
    ]

    for p, c, s, t in edge_samples:
        add_unique(items, used_keys, p, c, s, t)

# generation
def generate(case_type: str, seed: int, basename: str):
    rng = random.Random(seed)
    items: List[Tuple[int, str, str, int]] = []
    used_keys = set()

    # Choose N range based on case type
    if case_type == "small":
        N_min, N_max = 21, 100
    elif case_type == "medium":
        N_min, N_max = 200, 2000
    elif case_type == "large":
        N_min, N_max = 50000, 200000
    else:
        raise SystemExit("case_type must be: small, medium, or large")

    target_N = rng.randint(N_min, N_max)

    # Add deterministic edge cases first
    add_edge_cases(items, used_keys)

    # Fill the rest with random items
    while len(items) < target_N:
        p = rng.randint(0, MAX_P)
        city = rand_city(rng)
        code = rand_code(rng)
        t = rng.randint(0, MAX_T)
        add_unique(items, used_keys, p, city, code, t)

    # Shuffle to avoid already-sorted bias
    rng.shuffle(items)

    # Compute correct output via problem's sorting rules
    sorted_items = sort_items(items)

    in_name = f"{basename}.in"
    ans_name = f"{basename}.ans"

    with open(in_name, "w", encoding="utf-8") as fin:
        fin.write(f"{len(items)}\n")
        for p, c, s, t in items:
            fin.write(f"{p} {c} {s} {t}\n")

    with open(ans_name, "w", encoding="utf-8") as fans:
        for p, c, s, t in sorted_items:
            fans.write(f"{p} {c} {s} {t}\n")


def main():
    if len(sys.argv) != 4:
        print(
            "Usage: python3 gen_strange_post_office.py "
            "{small|medium|large} SEED BASENAME",
            file=sys.stderr,
        )
        sys.exit(1)

    case_type = sys.argv[1]
    seed = int(sys.argv[2])
    basename = sys.argv[3]
    generate(case_type, seed, basename)


if __name__ == "__main__":
    main()