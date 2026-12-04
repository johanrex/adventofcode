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


@cache
def process_barcode(barcode: str) -> int:
    barcode_length = len(barcode)
    found = False
    for instr_len in range(1, barcode_length + 1):
        for instr in itertools.product(colors, repeat=instr_len):
            instr = "".join(instr)
            if is_multiple_of(instr, barcode):
                print(
                    f"shortest instr for barcode: {barcode}, instr: {instr}, len: {instr_len}"
                )

                found = True
                break
        if found:
            break

    return instr_len


def part1(barcodes):
    total_nr_of_instr = 0

    for barcode in barcodes:
        instr_len = process_barcode(barcode)
        total_nr_of_instr += instr_len

    print("Part 1:", total_nr_of_instr)


# def part2(barcodes):
#     print("Part 2:", -1)


filename = "day04/example2"
filename = "day04/input"

colors = ["r", "o", "y", "g", "b", "v"]


barcodes = parse_utils.parse_strs(filename)
part1(barcodes)
# part2(barcodes)
