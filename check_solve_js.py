# Let's inspect solve.js in this repo to see how Cube.fromString validates and parses
with open('/Users/luxn/Documents/RnD projects/Windmill_cube/solve.js', 'r') as f:
    solve_js = f.read()

# Let's see how Cube is implemented in solve.js
import re
print("Length of solve.js:", len(solve_js))
matches = re.findall(r'function\s+([A-Za-z0-9_]+)', solve_js)
print("Functions in solve.js:", matches[:20])
