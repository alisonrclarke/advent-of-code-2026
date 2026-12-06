import copy
import math
import sys
from collections import defaultdict

import utils

test_mode = len(sys.argv) > 1
if test_mode:
    suffix = sys.argv[2] if len(sys.argv) > 2 else ""
    input_file = f"day06_test_input{suffix}.txt"
else:
    input_file = "day06_input.txt"

data = utils.input_as_lines(input_file)

# Create a graph where each key is a node, each value is list of connected nodes
# Each edge is essentially there twice, once for each end
graph = defaultdict(list)

for line in data:
    start, end_str = line.split("-")
    ends = end_str.split(",")
    graph[start].extend(ends)
    for e in ends:
        graph[e].append(start)


# dijkstra (thanks wikipedia)
def dijkstra(n):
    q = []
    q.append(n)
    prev = {}
    dist = {}
    prev[n] = None
    dist[n] = 0

    for u in graph:
        if u != n:
            prev[u] = None  # Predecessor of n2
            dist[u] = 9999999999  # Distance from n
            q.append(u)

    while q:
        min_dist = min(dist[u] for u in q)
        u = next(n2 for n2 in q if dist[n2] == min_dist)
        q.remove(u)

        for v in graph[u]:
            d = dist[u] + 1
            if d < dist[v]:
                prev[v] = u
                dist[v] = d

    return (dist, prev)


# Find corner nodes, with only 2 edges
corners = [n for n in graph if len(graph[n]) == 2]
corner_dists = []
corner_paths = []

# Get distances to each corner
for c in corners:
    (dists, path) = dijkstra(c)
    corner_dists.append(dists)
    corner_paths.append(path)

# Find node which has the same dist from each corner
middle = next(n for n in graph if len({c_dist[n] for c_dist in corner_dists}) == 1)

print("Part 1:", middle)

# Part 2: need to lay out on grid, transform and find final coordinates
# We have the paths, so lay it out on a simple grid - we'll adjust coordinates later on
grid_size = int(math.sqrt(len(graph)))
grid_positions = {}
grid = [[None] * grid_size for _ in range(grid_size)]

# Use first set of paths/distances
p = corners[0]
paths = corner_paths[0]
dists = corner_dists[0]
grid[0][0] = p
grid_positions[p] = 0

# Place nodes adjoining corner - doesn't matter which way round for now
grid[0][1] = graph[p][0]
grid_positions[graph[p][0]] = 1
grid[1][0] = graph[p][1]
grid_positions[graph[p][1]] = 1j

# Now iterate over distances
for i in range(2, max(dists.values()) + 1):
    nodes = [n for n in graph if dists[n] == i]

    for n in nodes:
        placed_neighbours = [n2 for n2 in graph[n] if n2 in grid_positions]
        if len(placed_neighbours) == 1:
            # Must be on an edge, so get direction
            p = grid_positions[placed_neighbours[0]]

            if p.real > 0:
                next_pos = p + 1
            else:
                next_pos = p + 1j
        elif len(placed_neighbours) == 2:
            next_pos = complex(
                max(grid_positions[n2].real for n2 in placed_neighbours),
                max(grid_positions[n2].imag for n2 in placed_neighbours),
            )
        else:
            raise ValueError()

        grid_positions[n] = next_pos
        grid[int(next_pos.imag)][int(next_pos.real)] = n

# Get target positions
if test_mode:
    known_positions = {
        "1": 11 + 20j,
        "2": 10 + 22j,
        "3": 12 + 20j,
    }
    target_id = "7"
else:
    known_positions = {
        "1": 47 + 30j,
        "2": 29 + 59j,
        "3": 56 + 35j,
    }
    target_id = "2026"


def flip_grid(ps):
    return {k: complex(v.imag, v.real) for k, v in ps.items()}


def rotate_grid(ps):
    return {k: complex(grid_size - v.imag - 1, v.real) for k, v in ps.items()}


# We can translate, flip or rotate the grid to get it into the right place
# Translation should be done last
# Try flipping and rotating in all combinations

final_val = None

for f in (0, 1):
    flipped = copy.copy(grid_positions)
    for i in range(f):
        flipped = flip_grid(flipped)

    for r in (0, 1, 2, 3):
        rotated = copy.copy(flipped)
        for i in range(r):
            rotated = rotate_grid(rotated)

        # Now do translation
        translation = known_positions["1"] - rotated["1"]
        translated = {k: v + translation for k, v in rotated.items()}

        # Check
        if all(translated[p] == known_positions[p] for p in known_positions):
            final_val = translated[target_id]
            break


print(f"Part 2: {int(final_val.real)},{int(final_val.imag)}")
