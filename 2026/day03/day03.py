import sys
import os

# silly python path manipulation
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from utils.grid import Grid


def parse(filename: str):
    with open(filename) as f:
        lines = [line.strip() for line in f]

    rows = len(lines)
    cols = len(lines[0])

    grid = Grid(len(lines), len(lines[0]), ".")
    for row in range(rows):
        for col in range(cols):
            if lines[row][col] == "#":
                grid.set(row, col, "#")

    return grid


def do_the_thing(grid: Grid):
    assert grid.rows == grid.cols

    p1_total_squares = 0
    p2_total_squares = 0

    # build set of tree positions
    all_poss = set()
    for row in range(grid.rows):
        for col in range(grid.cols):
            if grid.get(row, col) == "#":
                all_poss.add(Grid.Pos(row, col))

    # iterate over all positions. Treat current one as top left corner
    for p1 in all_poss:
        # grab another one to get an orientation to get started
        for p2 in all_poss:
            if p1 == p2:
                continue

            # prune some that are not the intended orientation
            if p1.row <= p2.row and p1.col <= p2.col:
                d_r = p2.row - p1.row
                d_c = p2.col - p1.col

                # walk clockwise from prev
                p3 = Grid.Pos(p2.row + d_c, p2.col - d_r)
                p4 = Grid.Pos(p3.row - d_r, p3.col - d_c)

                if (p3 in all_poss and p4 in all_poss) and (
                    # special case for not counting grid aligned squares twice
                    p1.row != p4.row
                ):
                    p2_total_squares += 1
                    if p1.row == p2.row and p1.col == p4.col:
                        p1_total_squares += 1

    print("Part 1:", p1_total_squares)
    print("Part 2:", p2_total_squares)


filename = "day03/example"
filename = "day03/input"

grid = parse(filename)
do_the_thing(grid)
