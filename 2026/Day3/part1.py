
with open("input.txt", "r") as file:
    grid = file.read().splitlines()

tree_positions = []
for row in grid:
    row_positions = []
    for i in range(0, len(row)):
        if row[i] == "#":
            row_positions.append(i)

    tree_positions.append(row_positions)

count = 0
for row1 in range(0, len(grid)-1):
    row1_trees = tree_positions[row1]
    for index1 in range(0, len(row1_trees)-1):
        for index2 in range(index1+1, len(row1_trees)):
            row2_index = row1 + row1_trees[index2] - row1_trees[index1]
            if row2_index >= len(grid):
                continue

            row2_trees = tree_positions[row2_index]
            if row1_trees[index1] in row2_trees and row1_trees[index2] in row2_trees:
                count += 1

print(count)
