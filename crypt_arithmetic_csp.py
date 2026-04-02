"""
Crypt-Arithmetic CSP Solver — Random Puzzle Generator
Generates a NEW valid puzzle every run using backtracking + MRV + forward checking.
"""

import random
import time

# ── Puzzle bank (word1, word2, result) ───────────────────────────────────────
PUZZLE_BANK = [
    ("BASE",  "BALL",  "GAMES"),
    ("COCA",  "COLA",  "OASIS"),
    ("HALF",  "TIME",  "FINAL"),
    ("GOLD",  "RUSH",  "STORY"),
    ("LEAN",  "MEAN",  "CLEAN"),
    ("DARK",  "MOON",  "NIGHT"),
    ("COOL",  "MINT",  "DRINK"),
    ("HARD",  "WORK",  "POWER"),
    ("BLUE",  "BIRD",  "CLOUD"),
    ("FIRE",  "SIDE",  "LIGHT"),
    ("TEAM",  "WORK",  "MAGIC"),
    ("SALT",  "LAKE",  "STORM"),
    ("ROCK",  "STAR",  "MUSIC"),
    ("TEST",  "CASE",  "SUITE"),
    ("DATA",  "SORT",  "ARRAY"),
    ("BEAT",  "DRUM",  "MARCH"),
    ("CROW",  "NEST",  "PERCH"),
    ("PALM",  "TREE",  "PLANT"),
    ("HAZE",  "MIST",  "STEAM"),
    ("SNAP",  "CHAT",  "PHOTO"),
]


# ── CSP helpers ───────────────────────────────────────────────────────────────

def word_val(word, assignment):
    """Convert a word to its numeric value given the current assignment."""
    val = 0
    for ch in word:
        val = val * 10 + assignment[ch]
    return val


def build_domains(w1, w2, result):
    """
    Create initial domains for every unique letter.
    Leading letters of each word cannot be 0.
    """
    letters = list(dict.fromkeys(w1 + w2 + result))   # unique, order-preserved
    domains = {l: list(range(10)) for l in letters}
    for leading in {w1[0], w2[0], result[0]}:
        domains[leading] = list(range(1, 10))
    return letters, domains


def is_consistent(assignment, w1, w2, result, letters):
    """
    Two checks:
      1. AllDifferent — no two letters share the same digit.
      2. Arithmetic   — only checked once all letters are assigned.
    """
    values = list(assignment.values())
    if len(values) != len(set(values)):
        return False
    if len(assignment) == len(letters):                 # fully assigned
        return word_val(w1, assignment) + word_val(w2, assignment) \
               == word_val(result, assignment)
    return True


def select_variable(assignment, domains, letters):
    """MRV: pick the unassigned variable with the smallest remaining domain."""
    unassigned = [l for l in letters if l not in assignment]
    return min(unassigned, key=lambda l: len(domains[l]))


def forward_check(assignment, domains, letters):
    """
    Prune values already used by assigned variables.
    Returns None if any domain becomes empty (dead-end).
    """
    used = set(assignment.values())
    new_domains = {}
    for l in letters:
        if l in assignment:
            continue
        pruned = [v for v in domains[l] if v not in used]
        if not pruned:
            return None           # dead-end
        new_domains[l] = pruned
    return new_domains


# ── Backtracking search ───────────────────────────────────────────────────────

call_count = 0

def backtrack(assignment, domains, w1, w2, result, letters):
    global call_count
    call_count += 1

    if len(assignment) == len(letters):
        return assignment.copy() if is_consistent(assignment, w1, w2, result, letters) else None

    var = select_variable(assignment, domains, letters)

    for value in domains[var]:
        assignment[var] = value

        if is_consistent(assignment, w1, w2, result, letters):
            new_domains = forward_check(assignment, domains, letters)
            if new_domains is not None:
                merged = {**domains, **new_domains}
                solution = backtrack(assignment, merged, w1, w2, result, letters)
                if solution:
                    return solution

        del assignment[var]

    return None


# ── Puzzle runner ─────────────────────────────────────────────────────────────

def solve_random_puzzle():
    global call_count
    random.shuffle(PUZZLE_BANK)

    for w1, w2, result in PUZZLE_BANK:
        letters, domains = build_domains(w1, w2, result)

        if len(letters) > 10:
            print(f"  Skipping {w1}+{w2}={result}: {len(letters)} unique letters > 10")
            continue

        print(f"\n  Trying:  {w1} + {w2} = {result}")
        print(f"  Letters: {letters}  ({len(letters)} unique)")

        call_count = 0
        start = time.perf_counter()
        solution = backtrack({}, {l: list(d) for l, d in domains.items()},
                              w1, w2, result, letters)
        elapsed = (time.perf_counter() - start) * 1000

        if solution:
            n1 = word_val(w1, solution)
            n2 = word_val(w2, solution)
            n3 = word_val(result, solution)

            print(f"\n{'='*46}")
            print(f"  PUZZLE   :  {w1} + {w2} = {result}")
            print(f"{'='*46}")
            print(f"  {'Letter':<8} {'Digit'}")
            print(f"  {'-'*16}")
            for letter in letters:
                print(f"  {letter:<8} {solution[letter]}")
            print(f"\n  {w1:<10} → {n1}")
            print(f"  {w2:<10} → {n2}")
            print(f"  {'─'*24}")
            print(f"  {result:<10} → {n3}")
            print(f"\n  Check:  {n1} + {n2} = {n3}  "
                  f"{'✓ CORRECT' if n1+n2==n3 else '✗ WRONG'}")
            print(f"  Steps:  {call_count}  |  Time: {elapsed:.2f} ms")
            print(f"{'='*46}")
            return

        else:
            print(f"  No solution ({call_count} steps, {elapsed:.2f} ms) — trying next puzzle")

    print("\n  No solvable puzzle found in this run. Re-run to try again.")


# ── Entry point ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("Crypt-Arithmetic CSP Solver")
    print("Algorithm: Backtracking + MRV heuristic + Forward checking")
    print("A new puzzle is selected randomly each run.\n")
    solve_random_puzzle()