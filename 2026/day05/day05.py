from collections import deque


def press_button(current_state: int, btn: str) -> int:

    if btn == "oct":
        new_state = int(oct(current_state)[2:])
    elif btn == "bksp":
        new_state = current_state // 10
    elif "->" in btn:
        assert btn[1:3] == "->"
        _from = btn[:1]
        to = btn[3:]
        new_state = int(str(current_state).replace(_from, to))
    elif btn.startswith("/"):
        divisor = int(btn[1:])
        new_state = current_state // divisor
    elif btn.startswith("*"):
        multiplier = int(btn[1:])
        new_state = current_state * multiplier
    elif btn.isnumeric():
        new_state = current_state * 10 + int(btn)

    return new_state


def dfs(current_state: int, buttons_pressed):
    if buttons_pressed >= 3:
        return current_state

    # do nothing case
    possible_states.add(current_state)

    # push putton case
    for btn in buttons:
        new_state = press_button(current_state, btn)
        possible_states.add(new_state)
        dfs(new_state, buttons_pressed + 1)


def bfs(starting_state):

    q = deque()
    q.append(starting_state)

    while q:
        current_state = q.popleft()
        possible_states.add(current_state)
        for btn in buttons:
            new_state = press_button(current_state, btn)
            if new_state in possible_states:
                continue

            if new_state > 9999:
                continue

            q.append(new_state)


filename = "day05/example"
filename = "day05/input"

with open(filename) as f:
    buttons = f.readline().strip().split(" ")
    buttons = [btn.replace("[", "").replace("]", "") for btn in buttons]

current_state = 0
possible_states = set()
dfs(0, 0)
print("Part 1:", sum(possible_states))

current_state = 0
possible_states = set()
bfs(0)
print("Part 2:", sum(possible_states))
