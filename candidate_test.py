# Let's count colors and check pieces
U_face = ['U']*9
D_face = ['D']*9

# Colors: U=Yellow, D=White, F=Orange, B=Red, R=Green, L=Blue
# Let's construct candidate states for the 4 side faces:
# Face R (Green center):
# [
#   L, R, R,
#   R, R, R,
#   L, R, R
# ]
R_face = [
    'L', 'R', 'R',
    'R', 'R', 'R',
    'L', 'R', 'R'
]

# Face F (Orange center):
# [
#   B, F, B,
#   F, F, B,
#   R, F, B
# ]
F_face = [
    'B', 'F', 'B',
    'F', 'F', 'B',
    'R', 'F', 'B'
]

# Face L (Blue center):
# [
#   L, R, B,
#   L, L, B,
#   L, B, B
# ] or similar?
# Let's check Image 1's right face:
# Col 0: Blue, Blue, Blue
# Col 1: Green, Blue, Red
# Col 2: Red, Red, Red
# Sliver: Orange, Orange, Orange
L_face = [
    'L', 'R', 'B',
    'L', 'L', 'B',
    'L', 'B', 'B'
]

# Face B (Red center):
# Col 0: Orange, Red, Orange
B_face = [
    'F', 'B', 'F',
    'B', 'B', 'F',
    'F', 'B', 'F'
]

import cube_validator as cv

candidates = [
    ("Candidate 1", R_face, F_face, L_face, B_face)
]

for name, r, f, l, b in candidates:
    str54 = ''.join(U_face) + ''.join(r) + ''.join(f) + ''.join(D_face) + ''.join(l) + ''.join(b)
    counts = {c: str54.count(c) for c in 'URFDLB'}
    print(f"\n{name} color counts:", counts)
    cp, co, ep, eo = cv.parse_facelet(str54)
    print("cp:", cp)
    print("co:", co)
    print("ep:", ep)
    print("eo:", eo)
