# Australia Map Coloring using CSP (Backtracking)

# States of Australia
states = ['WA', 'NT', 'SA', 'Q', 'NSW', 'V', 'T']

# Neighbor relationships
neighbors = {
    'WA': ['NT', 'SA'],
    'NT': ['WA', 'SA', 'Q'],
    'SA': ['WA', 'NT', 'Q', 'NSW', 'V'],
    'Q': ['NT', 'SA', 'NSW'],
    'NSW': ['Q', 'SA', 'V'],
    'V': ['SA', 'NSW'],
    'T': []   # Tasmania has no neighbors
}

# Aesthetic colors
colors = ['Purple', 'Lavender', 'Peach', 'Mint', 'SkyBlue']

# Dictionary to store assigned colors
color_map = {}

# Check if color assignment is valid
def is_valid(state, color):
    for neighbor in neighbors[state]:
        if neighbor in color_map and color_map[neighbor] == color:
            return False
    return True

# Backtracking function
def map_coloring(index):
    if index == len(states):
        return True

    state = states[index]

    for color in colors:
        if is_valid(state, color):
            color_map[state] = color

            if map_coloring(index + 1):
                return True

            del color_map[state]

    return False

# Solve the problem
if map_coloring(0):
    print("\nAustralia Map Coloring Solution:\n")
    for state in states:
        print(f"{state} -> {color_map[state]}")
else:
    print("No solution found.")