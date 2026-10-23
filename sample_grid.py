import read_png as rp

w1, h1, px1 = rp.read_png('/Users/luxn/.gemini/antigravity-ide/brain/10c5c5b0-68a3-41e3-8529-c9945de5dc62/.user_uploaded/media_1792666803477.png')
w2, h2, px2 = rp.read_png('/Users/luxn/.gemini/antigravity-ide/brain/10c5c5b0-68a3-41e3-8529-c9945de5dc62/.user_uploaded/media_1792666816463.png')

# In Image 2:
# Left face is Face R (x around 50..315)
# Right face is Face F (x around 320..530)
# Let's sample rows at y=260 (top), y=360 (mid), y=460 (bot)
print("=== IMAGE 2: Face R and Face F ===")
for r_name, y in [("Row 0 (Top)", 260), ("Row 1 (Mid)", 360), ("Row 2 (Bot)", 460)]:
    # Face R: col 0 (wide, x=130), col 1 (mid, x=250), col 2 (sliver, x=305)
    c0 = rp.classify_color(*px2[y][130])
    c1 = rp.classify_color(*px2[y][250])
    c2 = rp.classify_color(*px2[y][305])
    print(f"Face R {r_name}: Col0(wide)={c0}, Col1(center)={c1}, Col2(sliver)={c2}")

    # Face F: col 0 (wide, x=380), col 1 (mid, x=480), col 2 (sliver, x=520)
    f0 = rp.classify_color(*px2[y][380])
    f1 = rp.classify_color(*px2[y][480])
    f2 = rp.classify_color(*px2[y][520])
    print(f"Face F {r_name}: Col0(wide)={f0}, Col1(center)={f1}, Col2(sliver)={f2}")

# In Image 1:
# Left face is Face B (x around 60..175)
# Right face is Face L (x around 180..530)
print("\n=== IMAGE 1: Face B and Face L ===")
for r_name, y in [("Row 0 (Top)", 260), ("Row 1 (Mid)", 360), ("Row 2 (Bot)", 460)]:
    # Face B: col 0 (wide, x=130)
    b0 = rp.classify_color(*px1[y][130])
    # what about col 1 and col 2 of Face B? Let's check x=80, 110, 140
    print(f"Face B {r_name} (x=130): {b0}")

    # Face L: col 0 (sliver/narrow left, x=200), col 1 (mid, x=360), col 2 (wide right, x=470), sliver far right (x=530)
    l0 = rp.classify_color(*px1[y][200])
    l1 = rp.classify_color(*px1[y][360])
    l2 = rp.classify_color(*px1[y][470])
    l3 = rp.classify_color(*px1[y][530])
    print(f"Face L {r_name}: x=200:{l0}, x=360:{l1}, x=470:{l2}, x=530:{l3}")
