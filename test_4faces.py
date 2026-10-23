import cube_validator as cv

# Let's test this exact 4-face configuration!
# Faces in order: U, R, F, D, L, B
U = ['U']*9
D = ['D']*9

# R face:
# Col 0 (wide): L, R, L
# Col 1 (mid):  R, R, R
# Col 2 (sliver): R, R, R
# [r0c0, r0c1, r0c2, r1c0, r1c1, r1c2, r2c0, r2c1, r2c2]
R = [
    'L', 'R', 'R',
    'R', 'R', 'R',
    'L', 'R', 'R'
]

# F face:
# Col 0 (wide): B, F, R
# Col 1 (mid):  F, F, F
# Col 2 (sliver): B, B, B
F = [
    'B', 'F', 'B',
    'F', 'F', 'B',
    'R', 'F', 'B'
]

# L face:
# Col 0 (wide): F, B, F
# Col 1 (mid):  L, L, L
# Col 2 (sliver): L, L, L
L = [
    'F', 'L', 'L',
    'B', 'L', 'L',
    'F', 'L', 'L'
]

# B face:
# Col 0 (wide): R, L, B
# Col 1 (mid):  B, B, B
# Col 2 (sliver): F, F, F
B = [
    'R', 'B', 'F',
    'L', 'B', 'F',
    'B', 'B', 'F'
]

str54 = ''.join(U) + ''.join(R) + ''.join(F) + ''.join(D) + ''.join(L) + ''.join(B)
counts = {c: str54.count(c) for c in 'URFDLB'}
print("Color counts:", counts)

cp, co, ep, eo = cv.parse_facelet(str54)
print("cp:", cp)
print("co:", co)
print("ep:", ep)
print("eo:", eo)
