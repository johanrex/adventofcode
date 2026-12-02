from collections import Counter


def run_program(program: str) -> int:
    total_d = 0
    for i, next_instr in enumerate(program):
        pat_offset_curr = dists[pattern[total_d % len(pattern)]]
        pat_offset_next = dists[next_instr]

        if pat_offset_curr < pat_offset_next:
            d = pat_offset_next - pat_offset_curr
        elif pat_offset_curr > pat_offset_next:
            d = (len(pattern) - pat_offset_curr) + pat_offset_next
        else:
            d = len(pattern)

        total_d += d
    return total_d


def rearrange_program(program: str, start_waypoint: str) -> str:
    double_pattern = pattern * 2

    waypoint_reverse_patterns = {}
    for waypoint in pattern:
        pat_idx_start = double_pattern.index(waypoint)
        tmp = double_pattern[pat_idx_start + 1 : len(pattern) + pat_idx_start + 1]
        reverse_pattern = tmp[::-1]
        waypoint_reverse_patterns[waypoint] = reverse_pattern

    program_counter = Counter(program)

    new_program = []
    c = start_waypoint
    new_program.append(c)
    program_counter[c] -= 1
    curr_waypoint = new_program[-1]
    while len(new_program) < len(program):
        appended = False
        reverse_pattern = waypoint_reverse_patterns[curr_waypoint]
        for c in reverse_pattern:
            if program_counter[c] > 0:
                new_program.append(c)
                program_counter[c] -= 1
                appended = True
                break

        assert appended == True
        curr_waypoint = new_program[-1]

    new_program = "".join(new_program)
    # print(program, "->", new_program)
    return new_program


filename = "day02/example"
filename = "day02/input"

pattern = "roygbv"
dists = {c: pattern.index(c) for c in pattern}

with open(filename) as f:
    program = f.readline().strip()

print("Part 1:", run_program(program))

# testa alla starting waypoints. Det är säkert ett korkat sätt att göra det på. Kanske funkar att ta den som är mest frekvent istället.
max_dist = -1
for c in {c for c in program}:
    max_dist = max(max_dist, run_program(rearrange_program(program, c)))

print("Part 2:", max_dist)
