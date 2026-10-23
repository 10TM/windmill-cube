import math

# Exact geometry of Windmill cube from third.html
CORE_TILT = math.pi / 6 # 30 deg
cosT = math.cos(CORE_TILT)
sinT = math.sin(CORE_TILT)

class Vec3:
    def __init__(self, x, y, z):
        self.x = float(x)
        self.y = float(y)
        self.z = float(z)
    def dot(self, o):
        return self.x * o.x + self.y * o.y + self.z * o.z
    def add(self, o):
        return Vec3(self.x + o.x, self.y + o.y, self.z + o.z)
    def sub(self, o):
        return Vec3(self.x - o.x, self.y - o.y, self.z - o.z)
    def scale(self, s):
        return Vec3(self.x * s, self.y * s, self.z * s)
    def lerp(self, o, t):
        return Vec3(self.x + (o.x - self.x)*t, self.y + (o.y - self.y)*t, self.z + (o.z - self.z)*t)
    def negate(self):
        return Vec3(-self.x, -self.y, -self.z)
    def dist(self, o):
        return math.sqrt((self.x - o.x)**2 + (self.y - o.y)**2 + (self.z - o.z)**2)
    def __repr__(self):
        return f"({self.x:.3f}, {self.y:.3f}, {self.z:.3f})"

UX = Vec3(cosT, 0, -sinT)
UY = Vec3(0, 1, 0)
UZ = Vec3(sinT, 0, cosT)

H = 1.5
C = 0.44
GAP = 0.022

def create_base_box():
    v = [
        Vec3(-H, -H, -H),
        Vec3(H, -H, -H),
        Vec3(H, H, -H),
        Vec3(-H, H, -H),
        Vec3(-H, -H, H),
        Vec3(H, -H, H),
        Vec3(H, H, H),
        Vec3(-H, H, H)
    ]
    return [
        {'tag': 'U', 'normal': Vec3(0, 1, 0), 'verts': [v[3], v[7], v[6], v[2]]},
        {'tag': 'D', 'normal': Vec3(0, -1, 0), 'verts': [v[0], v[1], v[5], v[4]]},
        {'tag': 'F', 'normal': Vec3(0, 0, 1), 'verts': [v[4], v[5], v[6], v[7]]},
        {'tag': 'B', 'normal': Vec3(0, 0, -1), 'verts': [v[1], v[0], v[3], v[2]]},
        {'tag': 'R', 'normal': Vec3(1, 0, 0), 'verts': [v[5], v[1], v[2], v[6]]},
        {'tag': 'L', 'normal': Vec3(-1, 0, 0), 'verts': [v[0], v[4], v[7], v[3]]}
    ]

def clip_poly(faces, plane_normal, plane_dist):
    eps = 1e-5
    res = []
    cap_points = []
    for face in faces:
        verts = face['verts']
        out = []
        for i in range(len(verts)):
            a = verts[i]
            b = verts[(i + 1) % len(verts)]
            da = a.dot(plane_normal) - plane_dist
            db = b.dot(plane_normal) - plane_dist
            if da <= eps:
                out.append(a)
            if (da < -eps and db > eps) or (da > eps and db < -eps):
                p = a.lerp(b, da / (da - db))
                out.append(p)
                cap_points.append(p)
            elif abs(da) <= eps:
                cap_points.append(a)
        if len(out) >= 3:
            res.append({'tag': face['tag'], 'normal': face['normal'], 'verts': out})
    return res

cubies = {}
for ix in [-1, 0, 1]:
    for iy in [-1, 0, 1]:
        for iz in [-1, 0, 1]:
            if ix == 0 and iy == 0 and iz == 0:
                continue
            faces = create_base_box()
            coords = [ix, iy, iz]
            axes = [UX, UY, UZ]
            for a in range(3):
                val = coords[a]
                ax = axes[a]
                if val == -1:
                    faces = clip_poly(faces, ax, -C - GAP)
                elif val == 0:
                    faces = clip_poly(faces, ax, C - GAP)
                    faces = clip_poly(faces, ax.negate(), C - GAP)
                elif val == 1:
                    faces = clip_poly(faces, ax.negate(), -C - GAP)
            stickers = [f['tag'] for f in faces if f['tag'] != 'BODY']
            cubies[(ix, iy, iz)] = stickers

print(f"Total cubies: {len(cubies)}")
for k, v in sorted(cubies.items()):
    print(f"Grid ({k[0]:2d},{k[1]:2d},{k[2]:2d}): stickers={v}")
