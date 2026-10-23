import read_png as rp

# Load Image 1 and Image 2
w1, h1, px1 = rp.read_png('/Users/luxn/.gemini/antigravity-ide/brain/10c5c5b0-68a3-41e3-8529-c9945de5dc62/.user_uploaded/media_1792666803477.png')
w2, h2, px2 = rp.read_png('/Users/luxn/.gemini/antigravity-ide/brain/10c5c5b0-68a3-41e3-8529-c9945de5dc62/.user_uploaded/media_1792666816463.png')

# In Image 1, let's sample the top face (Yellow)
print("=== IMAGE 1 TOP FACE ===")
top_samples = [(300, 100), (200, 150), (400, 150), (300, 170)]
for x, y in top_samples:
    print(f"Top ({x},{y}): {rp.classify_color(*px1[y][x])}")

# In Image 2, let's sample the top face (Yellow)
print("=== IMAGE 2 TOP FACE ===")
for x, y in top_samples:
    print(f"Top ({x},{y}): {rp.classify_color(*px2[y][x])}")
