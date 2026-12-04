from functools import cache
import itertools
import os
import sys

# silly python path manipulation
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from utils import parse_utils


@cache
def is_multiple_of(p: str, s: str) -> bool:
    is_multiple = True

    p_len = len(p)
    s_len = len(s)

    p_multiple = s_len // p_len
    if s_len % p_len > 0:
        p_multiple += 1
    p_multiplied = p * p_multiple

    for s_c, p_c in zip(s, p_multiplied):
        if s_c == "?":
            continue

        if s_c != p_c:
            is_multiple = False
            break

    return is_multiple


def part1(barcodes):
    total_nr_of_instr = 0

    for barcode in barcodes:
        barcode_length = len(barcode)
        candidates = []
        for instr_length in range(1, barcode_length):
            for instr in itertools.product(colors, repeat=instr_length):
                if is_multiple_of("".join(instr), barcode):
                    candidates.append(instr)
            if len(candidates) > 0:
                candidates_with_length = [(len(cand), cand) for cand in candidates]
                candidates_with_length.sort()
                min_instr_len = candidates_with_length[0][0]
                min_instr = candidates_with_length[0][1]
                print(
                    f"shortest instr for barcode: {barcode}, instr: {''.join(min_instr)}, len: {min_instr_len}"
                )

                total_nr_of_instr += min_instr_len
                break

    print("Part 1:", total_nr_of_instr)


# def part2(barcodes):
#     print("Part 2:", -1)


filename = "day04/example"
filename = "day04/input"

colors = ["r", "o", "y", "g", "b", "v"]


barcodes = parse_utils.parse_strs(filename)
part1(barcodes)
# part2(barcodes)

# 6411 too low
# 7279 too low
# 45775 too high
