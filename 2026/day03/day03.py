import os
import sys

# silly python path manipulation
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from utils.grid import Grid

Pos = Grid.Pos


def parse(filename: str) -> set[Pos]:
    with open(filename) as f:
        lines = [line.strip() for line in f]

    all_positions = set()

    rows = len(lines)
    cols = len(lines[0])

    for row in range(rows):
        for col in range(cols):
            if lines[row][col] == "#":
                all_positions.add(Pos(row, col))

    return all_positions


def do_the_thing(all_positions: set[Pos]):

    p1_total_squares = 0
    p2_total_squares = 0

    # iterate over all positions. Treat current one as top left corner
    for p1 in all_positions:
        # grab another one to get an orientation to get started
        for p2 in all_positions:
            if p1 == p2:
                continue

            # prune some that are not the intended orientation
            if p1.row <= p2.row and p1.col <= p2.col:
                d_r = p2.row - p1.row
                d_c = p2.col - p1.col

                # walk clockwise from prev
                p3 = Pos(p2.row + d_c, p2.col - d_r)
                p4 = Pos(p3.row - d_r, p3.col - d_c)

                if (p3 in all_positions and p4 in all_positions) and (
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

all_positions = parse(filename)
do_the_thing(all_positions)
