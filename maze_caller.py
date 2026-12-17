from mazegenerator import MazeGenerator

# seed = 0 signifie no seed
maze_gen = MazeGenerator((20, 20), entry_cell=(1, 1), exit_cell=(18, 18),
                         perfect=False, seed=1)

# Get the maze structure
maze_grid = maze_gen.maze
shortest_path = maze_gen.shortest_path

print(f"Maze dimensions: {len(maze_grid[0])}x{len(maze_grid)}")
print(f"Entry: {maze_gen.maze_entry}, Exit: {maze_gen.maze_exit}")
print(f"Shortest path length: {len(shortest_path)}")
# Print le contenus.
for x in maze_grid:
    print(x)
# Print un maze
for x, a in enumerate(maze_grid):
    for y, b in enumerate(a):
        if x == maze_gen.maze_entry[0] and y == maze_gen.maze_entry[1]:
            print("ENT", end="",  sep="")
            continue
        if x == maze_gen.maze_exit[0] and y == maze_gen.maze_exit[1]:
            print("EXI", end="",  sep="")
            continue
        if b == 0:
            print("─┼─", end="",  sep="")
        if b == 1:
            print("─┬─", end="",  sep="")
        if b == 2:
            print("─┤ ", end="", sep="")
        if b == 3:
            print("─┐ ", end="", sep="")
        if b == 4:
            print("─┴─", end="", sep="")
        if b == 5:
            print("───", end="", sep="")
        if b == 6:
            print("─┘ ", end="", sep="")
        if b == 7:
            print("── ", end="", sep="")
        if b == 8:
            print(" ├─", end="", sep="")
        if b == 9:
            print(" ┌─", end="", sep="")
        if b == 10:
            print(" │ ", end="", sep="")
        if b == 11:
            print(" A ", end="", sep="")
        if b == 12:
            print(" └─", end="", sep="")
        if b == 13:
            print(" ──", end="", sep="")
        if b == 14:
            print(" V ", end="", sep="")
        if b == 15:
            print(" X ", end="", sep="")
    print("")

"""
│
─
┌
┐
└
┘
├
┤
┬
┴
┼
"""
