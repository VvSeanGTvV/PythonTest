# game_of_life.py
# Name: Sean Matthew M Gomboc
#
# Reflection answers (questions 1-4) go here, as comments:
# 1.
# (A) That it doesnt update properly, and shows the wrong one?
# (B) Ah, pretty much everything breaks, and accidentally replaces the gilder to a block
#
# 2.
# The cells reaches the bottom right corner of the 10x10 which @ generation 29 it drops to 4 then 30 its now 3 
# but returns back at 4 @ generation 31. That's due that we have a function called in_bounds(...), which means
# edge cells or beyond the grid literally counts as dead. But it'll squash to a BLOCK.
#
# 3. 
# Why max_steps? The find_period would loop forever, likewise imagine placing a glider in a infinite grid.
# That glider will keep going on and on, it'll never stop. It's same goes saying with Turing Machine, if it never reaches
# the stop signal, it'll keep going until an error occured or a stop signal.
#
# 4. 
# They explode, creating various blinker, block, and gliders, it reaches high in 157 @ around generation 176-ish,
# Nonetheless it may take longer for it to die down on a infinite grid.

import os # for sakes in Windows, currently the clear_screen does not work with the Windows Terminal or Windows CMD

import time

# ---------------------------------------------------------------
# Patterns. Leave these as they are.
# "#" is alive, "." is dead.
# ---------------------------------------------------------------

BLINKER = [".#.",
           ".#.",
           ".#."]

BLOCK = ["##",
         "##"]

BEEHIVE = [".##.",
           "#..#",
           ".##."]

TOAD = [".###",
        "###."]

GLIDER = [".#.",
          "..#",
          "###"]

R_PENTOMINO = [".##",
               "##.",
               ".#."]


# ---------------------------------------------------------------
# Provided code. Read it, but don't change it.
# ---------------------------------------------------------------

def make_grid(rows, cols):
    """Return a new grid with rows rows and cols columns, all False."""
    grid = []
    for r in range(rows):
        row = []
        for c in range(cols):
            row.append(False)
        grid.append(row)
    return grid


def grid_from_strings(lines):
    """Return a new grid built from a list of strings ("#" alive, "." dead)."""
    grid = []
    for line in lines:
        row = []
        for ch in line:
            row.append(ch == "#")
        grid.append(row)
    return grid


def show_grid(grid):
    """Return a string showing grid, one line per row. Does not print."""
    lines = []
    for row in grid:
        line = ""
        for cell in row:
            if cell:
                line += "#"
            else:
                line += "."
        lines.append(line)
    return "\n".join(lines)


def place_pattern(grid, pattern, top, left):
    """Copy pattern onto grid, with its top-left corner at grid[top][left].

    Changes grid. Returns nothing.
    """
    for r in range(len(pattern)):
        for c in range(len(pattern[r])):
            if pattern[r][c] == "#":
                print(grid[top + r][left + c], top+r, left+c)
                grid[top + r][left + c] = True


def run(grid, steps):
    """Return the grid after steps generations. Does not change grid."""
    for i in range(steps):
        grid = next_generation(grid)
    return grid


def find_period(grid, max_steps):
    """Return the first generation (1 to max_steps) that matches grid exactly.

    Returns None if none of them match.
    """
    current = grid
    for step in range(1, max_steps + 1):
        current = next_generation(current)
        if current == grid:
            return step
    return None

def clear_screen_windows(): # this is an extra function for sakes that Windows can clear
    """Clear the output, in Windows Terminal/CMD"""
    try:
       os.system('cls' if os.name == 'nt' else 'clear') 
    except ImportError:
        pass
    print("\033[2J\033[H", end="")

def clear_screen():
    """Clear the output, in Colab or in a terminal."""
    try:
        from IPython import get_ipython
        from IPython.display import clear_output
        if get_ipython() is not None:
            clear_output(wait=True)
            return
    except ImportError:
        pass
    print("\033[2J\033[H", end="")


def animate(grid, steps, delay=0.2):
    """Show grid, then the next steps generations, one at a time.

    Does not change grid. Returns the last generation shown.
    """
    for step in range(steps + 1):
        clear_screen_windows()
        print(f"Generation {step}   (alive: {count_alive(grid)})")
        print(show_grid(grid))
        if step < steps:
            time.sleep(delay)
            grid = next_generation(grid)
    return grid


# ---------------------------------------------------------------
# Your code starts here.
# ---------------------------------------------------------------

def count_alive(grid):
    """Return how many cells in grid are alive."""
    total = 0
    for row in grid:
        for cell in row:
            if cell: # returns whether its true or not a nil/null
                total += 1
    return total


def in_bounds(grid, row, col):
    """Return True if (row, col) is on the grid, False if it's off the edge."""
    # Step 2: replace this line with your code.
    return 0 <= row < len(grid) and 0 <= col < len(grid[0]) # it is more than 0 but less than the lengths grid.


def count_neighbors(grid, row, col):
    """Return how many of the 8 neighbors of (row, col) are alive.

    The cell itself doesn't count. Off-the-edge neighbors count as dead.
    """
    # Step 3: replace each comment with a line or two of code,
    # then delete the line that says pass.
    total = 0
    for dr in [-1, 0, 1]:
        for dc in [-1, 0, 1]:
            if (dr == 0 and dc == 0):
                continue # A. If dr and dc are both 0, this is the cell itself: skip it with continue.
            # B. Work out the neighbor's row and column.
            nr = row + dr # NR = Neighbor Row
            nc = col + dc # NC = Neighbor Col
            
            # C. If the neighbor is in bounds AND alive, add 1 to total.
            if (in_bounds(grid, nr, nc) and grid[nr][nc]):
                total += 1
    return total


def next_state(alive, neighbors):
    """Return True if a cell will be alive in the next generation."""
    # Step 4: replace this line with your code.
    if (alive):
        return neighbors == 2 or neighbors == 3
    return neighbors == 3


def next_generation(grid):
    """Return a NEW grid: the next generation. Does not change grid."""
    # Step 5: replace each comment with a line of code,
    # then delete the line that says pass.
    rows = len(grid)
    cols = len(grid[0])
    new_grid = make_grid(rows, cols)
    for r in range(rows):
        for c in range(cols):
            # A. Count the live neighbors of (r, c) in the OLD grid. (NA = Neighbors Alive)
            na = count_neighbors(grid, r, c)
            # B. Use next_state to decide whether (r, c) is alive next generation.
            alive_next = next_state(grid[r][c], na)
            # C. Store that answer in new_grid (not grid!).
            new_grid[r][c] = alive_next
    return new_grid


def population_history(grid, steps):
    """Return a list of the number of live cells at generations 0 to steps."""
    # Step 6: replace this line with your code.
    history = [count_alive(grid)]
    for _ in range(steps):
        grid = next_generation(grid) # we replaced the current grid with a new grid
        history.append(count_alive(grid)) # count them again with the new grid
    return history

# ---------------------------------------------------------------
# File Reader, for some cool dynamics!
# ---------------------------------------------------------------

def setup_by_file(filename):
    try:
        grid = None
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                if ("size" in line.lower()):
                    interpreter = line.split()
                    trueSize = interpreter[1].split('x')
                    grid = make_grid(int(trueSize[0]), int(trueSize[1]))
                    if grid: 
                        print(f"Created grid : {len(grid[0])}x{len(grid)}")

                if grid: 
                    if("place" in line.lower()):
                        interpreter = line.split()
                        patternName = interpreter[1].lower()
                        patternPosX = int(interpreter[2])
                        patternPosY = int(interpreter[3])
                        pattern = create_custom_pattern(f"patterns/{patternName}.txt")
                        place_pattern(grid, pattern, patternPosX, patternPosY)
                        print(f"Created Pattern At : TOP:{patternPosY} | LEFT:{patternPosX}")
        return grid
    except FileNotFoundError:
        print(f"NO FILE SETUP FOUND : {filename}")
        return None

def create_custom_pattern(filename):
    new_pattern = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                new_pattern.append(line)
            print(f"Successfully Loaded Pattern : {filename}")
    except FileNotFoundError:
        print(f"NO FILE PATTERN FOUND : {filename}")
        return None
    return new_pattern
            

# ---------------------------------------------------------------
# program functions
# ---------------------------------------------------------------

def demo(): 
    
    """Make a 15 x 30 grid, place at least three patterns, and animate it."""
    # Step 7: replace this line with your code.
    # This original code can run but its been moved over a txt file for convience.
    """g = make_grid(15, 30)
    place_pattern(g, GLIDER, 0, 0)
    place_pattern(g, BLINKER, 10, 20)
    place_pattern(g, BLOCK, 11, 5)
    animate(g, 45, .15)"""

    # The demo can run its own local code hence the commented out in Step 7.
    # but I've modified it to run with other txt file, creating some cool dynamics,
    # meaning creativity its endless and able to create your own pattern without modifying the code here
    animate(setup_by_file("demo15x30.txt"), 45, .15) # use the file included in the folder

    #Reflection Question to be used for answering
    #animate(setup_by_file("reflectionQ2.txt"), 45, .15)
    #animate(setup_by_file("reflectionQ4.txt"), 300, .15)


if __name__ == "__main__":
    # Put your test code here, one step at a time.

    # STEP ONE
    print(count_alive(grid_from_strings(BLINKER)))   # 3 (PASS)
    print(count_alive(grid_from_strings(GLIDER)))    # 5 (PASS)
    print(count_alive(make_grid(4, 4)))              # 0 (PASS)

    # STEP TWO
    blinker = grid_from_strings(BLINKER)
    print(in_bounds(blinker, 0, 0))      # True (PASS)
    print(in_bounds(blinker, 2, 2))      # True (PASS)
    print(in_bounds(blinker, 3, 0))      # False (PASS)
    print(in_bounds(blinker, 0, -1))     # False (PASS)

    # STEP THREE
    blinker = grid_from_strings(BLINKER)
    print(count_neighbors(blinker, 1, 1))   # 2  (the cell itself doesn't count) (PASS)
    print(count_neighbors(blinker, 1, 0))   # 3 (PASS)
    print(count_neighbors(blinker, 0, 0))   # 2 (PASS)
    print(count_neighbors(blinker, 0, 1))   # 1 (PASS)

    glider = grid_from_strings(GLIDER)
    for row in range(3):
        counts = []
        for col in range(3):
            counts.append(count_neighbors(glider, row, col))
        print(counts)
    # [1, 1, 2] (PASS)
    # [3, 5, 3] (PASS)
    # [1, 3, 2] (PASS)

    # STEP FOUR
    print(next_state(True, 1))    # False (PASS)
    print(next_state(True, 2))    # True (PASS)
    print(next_state(True, 3))    # True (PASS)
    print(next_state(True, 4))    # False (PASS)
    print(next_state(False, 2))   # False (PASS)
    print(next_state(False, 3))   # True (PASS)

    # STEP FIVE
    blinker = grid_from_strings(BLINKER)
    nxt = next_generation(blinker)
    print(show_grid(nxt)) # (PASS)
    # ...
    # ###
    # ...
    print(show_grid(blinker))     # unchanged! (PASS)
    # .#.
    # .#.
    # .#.
    print(show_grid(next_generation(nxt)))   # back where it started (PASS)
    # .#.
    # .#.
    # .#.

    block = grid_from_strings(BLOCK)
    print(next_generation(block) == block)   # True   (a block never changes) (PASS)

    #STEP FIVE (CONTINUED)
    g = make_grid(6, 6)
    place_pattern(g, GLIDER, 0, 0)
    print(show_grid(run(g, 4)))   # the glider has moved one square down and one right
    # ......
    # ..#...
    # ...#..
    # .###..
    # ......
    # ......

    g = make_grid(5, 5)
    place_pattern(g, BLINKER, 1, 1)
    print(find_period(g, 10))     # 2  (PASS)

    g = make_grid(8, 8)
    place_pattern(g, GLIDER, 1, 1)
    print(find_period(g, 20))     # None   (a glider never comes back to where it started)  (PASS)

    #STEP SIX
    g = make_grid(5, 5)
    place_pattern(g, BLINKER, 1, 1)
    print(population_history(g, 4))   # [3, 3, 3, 3, 3]  (PASS)

    g = make_grid(8, 8)
    place_pattern(g, GLIDER, 1, 1)
    print(population_history(g, 6))   # [5, 5, 5, 5, 5, 5, 5]
    print(count_alive(g))             # 5   (g itself didn't change)  (PASS)

    demo()
    pass
