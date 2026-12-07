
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
    for column1 in row1_trees:

        for row2 in range(row1, len(grid)):
            row2_trees = tree_positions[row2]
            for column2 in row2_trees:
                if column2 <= column1:
                    continue

                point3 = (row2+column2-column1, column2-(row2-row1))
                point4 = (column2-column1+row1, -row2+row1+column1)
                if point3[0] >= len(grid) or point4[0] >= len(grid):
                    continue

                if point3[1] < 0 or point4[1] < 0:
                    continue

                if grid[point3[0]][point3[1]] == "#" and grid[point4[0]][point4[1]] == "#":
                    count += 1

print(count)
