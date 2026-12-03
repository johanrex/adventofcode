from grid import Grid

p1 = Grid.Pos(1, 2)
p2 = Grid.Pos(1, 3)

assert set([p1, p1, p2, p2]) == {p1, p2}


grid = Grid(3, 3, ".")
grid.set(0, 0, "1")
grid.set(0, 1, "2")
grid.set(0, 2, "3")
grid.set(1, 0, "4")
grid.set(1, 1, "5")
grid.set(1, 2, "6")
grid.set(2, 0, "7")
grid.set(2, 1, "8")
grid.set(2, 2, "9")
grid.rotate()

assert grid.get(0, 0) == "4"
assert grid.get(0, 1) == "1"
assert grid.get(0, 2) == "2"
assert grid.get(1, 0) == "7"
assert grid.get(1, 1) == "5"
assert grid.get(1, 2) == "3"
assert grid.get(2, 0) == "8"
assert grid.get(2, 1) == "9"
assert grid.get(2, 2) == "6"
