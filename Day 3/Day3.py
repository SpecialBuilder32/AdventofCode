# Advent of Code 2026
# Day 3 - Tree Squares Detection

# Pt 1 Start Time: 3:37 PM
# Pt 1 End Time: 4:20 PM (43min)
# Pt 2 End Time: 4:56 PM (36min)

import numpy as np

# read input map to numpy array
with open("Day 3/Day3_Input.txt") as f:
    forest = []
    for line in f.readlines():
        forest.append(list(map(int, line.replace(".", "0").replace("#", "1").strip()))) # 1 for tree, 0 for no-tree
    forest = np.array(forest)

y_size, x_size = forest.shape
found_squares = 0
addtl_rotated_squares = 0

# db_forest = np.arange(forest.size).reshape(forest.shape)
# print(db_forest)

# from each coordinate (except the final row/column) check for a valid square of trees in + direction
for is_tree in (nditer:=np.nditer(forest[:-1,:-1], flags=['multi_index'])):
    if not is_tree:
        continue
    x, y = nditer.multi_index

    # Pt 1 - check possible orthogonal squares
    for sq_size in range(1, min(y_size-y, x_size-x)):
        square_check = forest[[x, x, x+sq_size, x+sq_size], [y, y+sq_size, y, y+sq_size]].reshape(2,2)
        if square_check.sum() == 4:
            # all 4 corners are trees!
            found_squares += 1

        # Pt 2 - also check 'rotated' squares
        for rot in range(1,max(x_size-x, y_size-y)): # note, 'rot' is the number of spaces we shift the corners from the starting nxn square. This will expand the square 
            # but we really don't care about it's new actual size for this puzzle
            corners = (np.array([x, x+rot, x+sq_size, x+sq_size+rot]), np.array([y, y+sq_size, y-rot, y+sq_size-rot]))
            # print(f"checking {rot=} with {sq_size=}, {corners=}")
            if np.any(corners[0] < 0) or np.any(corners[1] < 0) or np.any(corners[0] >= x_size) or np.any(corners[1] >= y_size):
                # rotation is out of bounds, further rotations will also be
                break
            square_check = forest[corners]
            # print(db_forest[corners])

            if square_check.sum() == 4:
                addtl_rotated_squares += 1
                # print(f"found a rot'd square!")

print(f"There are {found_squares} square arrangements of trees in the map, or {found_squares + addtl_rotated_squares} with rotation")

# BUT TAKES A WHILE TO RUN :(
