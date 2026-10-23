# Pure Python implementation of cube.js corner/edge validation
centerColor = ['U', 'R', 'F', 'D', 'L', 'B']

# _U(x) = x - 1
# _R(x) = 9 + x - 1
# _F(x) = 18 + x - 1
# _D(x) = 27 + x - 1
# _L(x) = 36 + x - 1
# _B(x) = 45 + x - 1

def U(x): return x - 1
def R(x): return 9 + x - 1
def F(x): return 18 + x - 1
def D(x): return 27 + x - 1
def L(x): return 36 + x - 1
def B(x): return 45 + x - 1

cornerFacelet = [
    [U(9), R(1), F(3)],
    [U(7), F(1), L(3)],
    [U(1), L(1), B(3)],
    [U(3), B(1), R(3)],
    [D(3), F(9), R(7)],
    [D(1), L(9), F(7)],
    [D(7), B(9), L(7)],
    [D(9), R(9), B(7)]
]

cornerColor = [
    ['U', 'R', 'F'],
    ['U', 'F', 'L'],
    ['U', 'L', 'B'],
    ['U', 'B', 'R'],
    ['D', 'F', 'R'],
    ['D', 'L', 'F'],
    ['D', 'B', 'L'],
    ['D', 'R', 'B']
]

edgeFacelet = [
    [U(6), R(2)],
    [U(8), F(2)],
    [U(4), L(2)],
    [U(2), B(2)],
    [D(6), R(8)],
    [D(2), F(8)],
    [D(4), L(8)],
    [D(8), B(8)],
    [F(6), R(4)],
    [F(4), L(6)],
    [B(6), L(4)],
    [B(4), R(6)]
]

edgeColor = [
    ['U', 'R'],
    ['U', 'F'],
    ['U', 'L'],
    ['U', 'B'],
    ['D', 'R'],
    ['D', 'F'],
    ['D', 'L'],
    ['D', 'B'],
    ['F', 'R'],
    ['F', 'L'],
    ['B', 'L'],
    ['B', 'R']
]

def parse_facelet(str54):
    assert len(str54) == 54, f"Length {len(str54)} != 54"
    cp = [None]*8
    co = [None]*8
    for i in range(8):
        for ori in range(3):
            ref = str54[cornerFacelet[i][ori]]
            if ref in ('U', 'D'):
                break
        else:
            ori = 0
        col1 = str54[cornerFacelet[i][(ori + 1) % 3]]
        col2 = str54[cornerFacelet[i][(ori + 2) % 3]]
        for j in range(8):
            if col1 == cornerColor[j][1] and col2 == cornerColor[j][2]:
                cp[i] = j
                co[i] = ori % 3
                break

    ep = [None]*12
    eo = [None]*12
    for i in range(12):
        for j in range(12):
            if str54[edgeFacelet[i][0]] == edgeColor[j][0] and str54[edgeFacelet[i][1]] == edgeColor[j][1]:
                ep[i] = j
                eo[i] = 0
                break
            if str54[edgeFacelet[i][0]] == edgeColor[j][1] and str54[edgeFacelet[i][1]] == edgeColor[j][0]:
                ep[i] = j
                eo[i] = 1
                break
    return cp, co, ep, eo

print("Validator initialized!")
