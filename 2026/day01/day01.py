import math
from collections import Counter


def parse(filename):
    with open(filename) as f:
        return Counter([int(line.strip()) for line in f])


filename = "day01/example"
filename = "day01/input"

c = parse(filename)

tpls = [tpl for tpl in c.items()]
tpls.sort(key=lambda x: x[1], reverse=True)
most_common = [k for k, v in tpls[:3]]
least_common = [k for k, v in tpls[-3:]]
print("Part 1:", math.prod(most_common))
print("Part 2:", math.prod(least_common))
