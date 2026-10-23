# Let's count the stickers from Photos 1 & 2:
# R face (from Photo 2 left face):
# col 0: [L, R, L] (Blue, Green, Blue)
# col 1: [R, R, R] (Green, Green, Green)
# col 2 (sliver): [R, R, R] (Green, Green, Green)
# Total for R face:
# 2 Blue ('L'), 7 Green ('R')

# F face (from Photo 2 right face):
# col 0: [B, F, R] (Red, Orange, Green)
# col 1: [F, F, F] (Orange, Orange, Orange)
# col 2: wait, what is col 2 vs sliver?
# In Photo 2, F face has 3 columns:
# wide column on left: [B, F, R]
# center column: [F, F, F]
# right sliver: [B, B, B] or [B, F, B]?
# If sliver is [B, B, B]:
# F face has: 1 Green ('R'), 4 Orange ('F'), 4 Red ('B')

# Now B and L faces from Photo 1:
# In Photo 1:
# Right face has:
# col 0: [L, L, L] (3 Blue)
# col 1: [R, L, B] (1 Green, 1 Blue, 1 Red)
# col 2: [B, B, B] (3 Red)
# sliver: [F, F, F] (3 Orange)
# Wait! In Photo 1, that face has FOUR columns visible?
# No, one of them is the adjacent face in perspective!
