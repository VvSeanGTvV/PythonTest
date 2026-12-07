# Recursion and the Towers of Hanoi
# Name: Sean Matthew Gomboc
#
# Write your answers to the questions in Parts 1, 3, and 5 as comments here.

# Part 1:
# when using mystery(2), it prints the following
# before 2
# after 1
# before 1
# after 0
# liftoff!
# woah I did not get that right! :], probably because I would've thought the print("after", n) would show up after the before.
# Anyway this what it would've print:
# before 2
# before 1
# liftoff!
# after 1
# after 2

# Part 3:
#

# Part 5:
#



# ---------------------------------------------------------------------------
# Part 1: trace this one by hand before you run it. (You don't change it.)
# ---------------------------------------------------------------------------

def mystery(n):
    if n == 0:
        print("liftoff!")
    else:
        print("before", n)
        mystery(n - 1)
        print("after", n)


# ---------------------------------------------------------------------------
# Part 2: two small recursive functions
# ---------------------------------------------------------------------------

def power(base, exponent):
    # base case:

    # recursive case:

    pass


def count_letter(word, letter):
    # base case:

    # recursive case:

    pass


# ---------------------------------------------------------------------------
# Part 4: the Towers of Hanoi
# ---------------------------------------------------------------------------

def hanoi(n, source, target, spare):
    # base case:

    # recursive case:

    pass


# ---------------------------------------------------------------------------
# Provided code. You don't need to change (or read) anything below this line.
# ---------------------------------------------------------------------------

moves = []

def move(source, target):
    """Move the top disk from peg source to peg target."""
    moves.append((source, target))
    print(f"Move a disk from {source} to {target}")


def check_hanoi(n):
    """Run hanoi(n, "A", "C", "B") and check every move on a pretend board."""
    moves.clear()
    print(f"--- hanoi({n}, \"A\", \"C\", \"B\") ---")
    try:
        hanoi(n, "A", "C", "B")
    except RecursionError:
        print("Your hanoi kept calling itself and never stopped (RecursionError).")
        print("Check your base case. Does every call get closer to it?")
        return
    pegs = {"A": list(range(n, 0, -1)), "B": [], "C": []}
    for number, (source, target) in enumerate(moves, start=1):
        if source not in pegs or target not in pegs:
            print(f"Move {number}: there's no peg called {source!r} or {target!r}. The pegs are A, B, and C.")
            return
        if len(pegs[source]) == 0:
            print(f"Move {number}: tried to move a disk from {source}, but {source} is empty.")
            return
        disk = pegs[source][-1]
        if len(pegs[target]) > 0 and pegs[target][-1] < disk:
            print(f"Move {number} ({source} to {target}): tried to put disk {disk} on top of disk {pegs[target][-1]}.")
            print("A bigger disk can't go on a smaller one. Right before that move, the pegs looked like this")
            print("(bottom disk first):")
            for name in "ABC":
                print(f"  {name}: {pegs[name]}")
            return
        pegs[target].append(pegs[source].pop())
    if n > 0 and len(moves) == 0:
        print("Your hanoi didn't make any moves. (Is it still just pass?)")
    elif pegs["C"] == list(range(n, 0, -1)):
        print(f"Solved! {n} disk(s) in {len(moves)} move(s).")
    else:
        print("Every move was legal, but the disks didn't all end up on C.")
        print("The pegs ended up like this (bottom disk first):")
        for name in "ABC":
            print(f"  {name}: {pegs[name]}")


if __name__ == "__main__":
    # Try things out here. Add more tests of your own.
    # (Run mystery(2) only after you've written down your prediction for Part 1.)
    print(power(2, 10))
    print(count_letter("banana", "a"))
    check_hanoi(1)
    check_hanoi(2)
    check_hanoi(3)
