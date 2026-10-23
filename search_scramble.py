# Search for the user's exact scramble in <U, U', U2, D, D', D2, R2, L2, F2, B2>
import cube_validator as cv

# 3x3 permutation representations for U, D, R2, L2, F2, B2
# Solved state:
# cp = [0, 1, 2, 3, 4, 5, 6, 7]
# ep = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]

# URF=0, UFL=1, ULB=2, UBR=3, DFR=4, DLF=5, DBL=6, DRB=7
# UR=0, UF=1, UL=2, UB=3, DR=4, DF=5, DL=6, DB=7, FR=8, FL=9, BL=10, BR=11

# Moves in Phase 2 group:
# U: corners cycle (0, 1, 2, 3) -> 3 goes to 0, 0 to 1, 1 to 2, 2 to 3
# ep: (0, 1, 2, 3) -> 3 to 0, 0 to 1, 1 to 2, 2 to 3

# Let's write standard move application for corners and edges in Phase 2 (orientation stays 0!):
def apply_move(state, m):
    cp, ep = state
    new_cp = list(cp)
    new_ep = list(ep)
    if m == 'U':
        # cycle 0->1->2->3->0: [c3, c0, c1, c2, c4, c5, c6, c7]
        new_cp[0], new_cp[1], new_cp[2], new_cp[3] = cp[3], cp[0], cp[1], cp[2]
        new_ep[0], new_ep[1], new_ep[2], new_ep[3] = ep[3], ep[0], ep[1], ep[2]
    elif m == "U'":
        new_cp[0], new_cp[1], new_cp[2], new_cp[3] = cp[1], cp[2], cp[3], cp[0]
        new_ep[0], new_ep[1], new_ep[2], new_ep[3] = ep[1], ep[2], ep[3], ep[0]
    elif m == 'U2':
        new_cp[0], new_cp[1], new_cp[2], new_cp[3] = cp[2], cp[3], cp[0], cp[1]
        new_ep[0], new_ep[1], new_ep[2], new_ep[3] = ep[2], ep[3], ep[0], ep[1]
    elif m == 'D':
        # cycle 4->7->6->5->4 (clockwise from bottom)
        new_cp[4], new_cp[5], new_cp[6], new_cp[7] = cp[5], cp[6], cp[7], cp[4]
        new_ep[4], new_ep[5], new_ep[6], new_ep[7] = ep[5], ep[6], ep[7], ep[4]
    elif m == "D'":
        new_cp[4], new_cp[5], new_cp[6], new_cp[7] = cp[7], cp[4], cp[5], cp[6]
        new_ep[4], new_ep[5], new_ep[6], new_ep[7] = ep[7], ep[4], ep[5], ep[6]
    elif m == 'D2':
        new_cp[4], new_cp[5], new_cp[6], new_cp[7] = cp[6], cp[7], cp[4], cp[5]
        new_ep[4], new_ep[5], new_ep[6], new_ep[7] = ep[6], ep[7], ep[4], ep[5]
    elif m == 'R2':
        # swaps (URF 0, DRB 7), (UBR 3, DFR 4)
        # swaps UR 0, DR 4; FR 8, BR 11
        new_cp[0], new_cp[7] = cp[7], cp[0]
        new_cp[3], new_cp[4] = cp[4], cp[3]
        new_ep[0], new_ep[4] = ep[4], ep[0]
        new_ep[8], new_ep[11] = ep[11], ep[8]
    elif m == 'L2':
        # swaps (UFL 1, DBL 6), (ULB 2, DLF 5)
        # swaps UL 2, DL 6; FL 9, BL 10
        new_cp[1], new_cp[6] = cp[6], cp[1]
        new_cp[2], new_cp[5] = cp[5], cp[2]
        new_ep[2], new_ep[6] = ep[6], ep[2]
        new_ep[9], new_ep[10] = ep[10], ep[9]
    elif m == 'F2':
        # swaps (URF 0, DLF 5), (UFL 1, DFR 4)
        # swaps UF 1, DF 5; FR 8, FL 9
        new_cp[0], new_cp[5] = cp[5], cp[0]
        new_cp[1], new_cp[4] = cp[4], cp[1]
        new_ep[1], new_ep[5] = ep[5], ep[1]
        new_ep[8], new_ep[9] = ep[9], ep[8]
    elif m == 'B2':
        # swaps (ULB 2, DRB 7), (UBR 3, DBL 6)
        # swaps UB 3, DB 7; BL 10, BR 11
        new_cp[2], new_cp[7] = cp[7], cp[2]
        new_cp[3], new_cp[6] = cp[6], cp[3]
        new_ep[3], new_ep[7] = ep[7], ep[3]
        new_ep[10], new_ep[11] = ep[11], ep[10]
    return tuple(new_cp), tuple(new_ep)

# Function to get facelet string from cp, ep
def get_facelets(cp, ep):
    # build 54 string
    res = ['?']*54
    # U and D
    for i in range(9): res[i] = 'U'; res[27+i] = 'D'
    # Centers:
    res[13] = 'R'; res[22] = 'F'; res[40] = 'L'; res[49] = 'B'
    # Corners:
    for i in range(8):
        orig_corner = cp[i]
        # in Phase 2, co is always 0
        cols = cv.cornerColor[orig_corner]
        f_indices = cv.cornerFacelet[i]
        for k in range(3):
            res[f_indices[k]] = cols[k]
    # Edges:
    for i in range(12):
        orig_edge = ep[i]
        cols = cv.edgeColor[orig_edge]
        f_indices = cv.edgeFacelet[i]
        for k in range(2):
            res[f_indices[k]] = cols[k]
    return ''.join(res)

print("Phase 2 move engine ready!")
