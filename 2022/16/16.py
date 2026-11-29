import itertools
import os
import re
import matplotlib

matplotlib.use("Agg")  # so we can write to an image buffer
import matplotlib.pyplot as plt
import networkx as nx

PAT = re.compile(
    r"Valve (.*) has flow rate=(\d+); tunnel(s)? lead(s)? to valve(s)? (.*)"
)
FLOW_RATE = "flow_rate"

memo = {}


def parse_line(line: str) -> tuple[str, int, set[str]]:
    m = re.match(PAT, line)

    assert m is not None

    valve_name = m.group(1)
    flow_rate = int(m.group(2))
    neighbors = set(m.group(6).split(", "))

    assert flow_rate >= 0

    return (valve_name, flow_rate, neighbors)


def nx_parse_input(filename) -> nx.Graph:
    g = nx.Graph()

    with open(filename) as f:
        lines = f.readlines()
        for line in lines:
            valve_name, flow_rate, neighbors = parse_line(line.strip())

            g.add_node(valve_name, flow_rate=flow_rate)
            for neighbor in neighbors:
                g.add_edge(valve_name, neighbor)

    return g


def nx_generate_image(g, filename="16/valve_graph.png"):
    os.makedirs(os.path.dirname(filename), exist_ok=True)

    pos = nx.spring_layout(g, seed=7)
    node_colors = [
        "tomato" if g.nodes[node][FLOW_RATE] > 0 else "lightgray" for node in g.nodes
    ]
    node_labels = {node: f"{node}\n{g.nodes[node][FLOW_RATE]}" for node in g.nodes}

    fig, ax = plt.subplots(figsize=(14, 10))
    nx.draw_networkx_nodes(g, pos, node_color=node_colors, node_size=900, ax=ax)
    nx.draw_networkx_edges(g, pos, width=2, alpha=0.8, ax=ax)
    nx.draw_networkx_labels(g, pos, labels=node_labels, font_size=10, ax=ax)

    ax.set_axis_off()
    fig.tight_layout()
    fig.savefig(filename, dpi=200)
    plt.close(fig)

    return filename


def dfs(
    current_valve: str,
    current_time: int,
    open_valves: frozenset[str],
    total_time: int,
) -> int:

    key = (
        current_valve,
        current_time,
        open_valves,
    )
    if key in memo:
        return memo[key]

    # this keeps track of the maximum pressure that can be released from this state onward to max recursive depth
    max_pressure = 0

    if current_time < total_time:
        # open current valve, if not already open
        if (
            current_valve not in open_valves
            and current_valve in valves_with_positive_flow
        ):
            current_valve_flow_rate = g.nodes[current_valve][FLOW_RATE]

            added = current_valve_flow_rate * (total_time - current_time)
            candidate = added + dfs(
                current_valve,
                current_time + 1,
                open_valves | {current_valve},
                total_time,
            )
            max_pressure = max(max_pressure, candidate)

        else:
            # go to all other (relevant) nodes
            for other_valve in valves_with_positive_flow:
                if other_valve != current_valve and other_valve not in open_valves:
                    time_to_travel = int(dists[current_valve][other_valve])
                    if current_time + time_to_travel <= total_time:
                        candidate = dfs(
                            other_valve,
                            current_time + time_to_travel,
                            open_valves,
                            total_time,
                        )
                        max_pressure = max(max_pressure, candidate)

    memo[key] = max_pressure

    return max_pressure


if __name__ == "__main__":
    filename = "16/example"
    filename = "16/input"

    g = nx_parse_input(filename)

    # use floyd-warshall to get the distances to all pairs of nodes
    dists = nx.floyd_warshall(g)

    # nx_generate_image(g, "16/valve_graph.png")

    valves_with_positive_flow = {
        node for node, data in g.nodes(data=True) if data[FLOW_RATE] > 0
    }

    max_pressure_p1 = dfs("AA", 1, frozenset(), 30)
    print("Part 1:", max_pressure_p1)

    max_pressure_p2 = 0

    # reset the cache since we're using a different time limit.
    memo = {}

    for i in range(len(valves_with_positive_flow) // 2):
        combinations = itertools.combinations(valves_with_positive_flow, i + 1)
        for combination in combinations:
            set1 = frozenset(combination)
            set2 = frozenset(valves_with_positive_flow - set1)
            tmp_max_1 = dfs("AA", 1, set1, 26)
            tmp_max_2 = dfs("AA", 1, set2, 26)
            max_pressure_p2 = max(max_pressure_p2, tmp_max_1 + tmp_max_2)

    print("Part 2:", max_pressure_p2)
