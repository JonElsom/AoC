# -*- coding: utf-8 -*-
"""
Created on Wed Dec  3 09:35:06 2026

@author: Jon
""" 

import re
from collections import deque
from math import isqrt
 
# Known positions: {light_id: (x, y)}
KNOWN = {1: (47, 30), 2: (29, 59), 3: (56, 35)}


def find_nth(haystack: str, needle: str, n: int) -> int:
    start = haystack.find(needle)
    while start >= 0 and n > 1:
        start = haystack.find(needle, start+len(needle))
        n -= 1
    return start
 
def distances(graph, start):
    """Number of steps from start to every light (breadth-first search)."""
    dist = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for nb in graph[node]:
            if nb not in dist:
                dist[nb] = dist[node] + 1
                queue.append(nb)
    return dist
 
 
def grid_positions(graph):
    """Give every light a (column, row), measured from one corner."""
    n = isqrt(len(graph))
    if n * n != len(graph):
        raise ValueError(f"{len(graph)} lights do not make a square")
 
    corners = [k for k, v in graph.items() if len(v) == 2]
    if len(corners) != 4:
        raise ValueError(f"Expected 4 corners, found {len(corners)}")
 
    d0 = distances(graph, corners[0])
    # A neighbouring corner is n-1 steps away (the opposite one is 2n-2)
    other = next(c for c in corners if d0[c] == n - 1)
    d1 = distances(graph, other)
 
    pos = {}
    for node in graph:
        col = (d0[node] - d1[node] + n - 1) // 2
        pos[node] = (col, d0[node] - col)
    return pos
 
 
def assign_coordinates(graph, known):
    """Rotate/mirror and shift the grid so it matches the known lights."""
    pos = grid_positions(graph)
    solutions = []
 
    for swap in (False, True):
        for sx in (1, -1):
            for sy in (1, -1):
                def turn(p):
                    a, b = (p[1], p[0]) if swap else p
                    return sx * a, sy * b
 
                # Each known light implies a shift; they must all agree
                shifts = set()
                for light, (x, y) in known.items():
                    a, b = turn(pos[light])
                    shifts.add((x - a, y - b))
 
                if len(shifts) == 1:
                    dx, dy = shifts.pop()
                    coords = {}
                    for light, p in pos.items():
                        a, b = turn(p)
                        coords[light] = (a + dx, b + dy)
                    solutions.append(coords)
 
    if len(solutions) != 1:
        raise ValueError(f"{len(solutions)} ways to fit the known lights, expected 1")
    coords = solutions[0]
 
    # Sanity check: connected lights must be exactly one unit apart
    for node, nbs in graph.items():
        for nb in nbs:
            (x1, y1), (x2, y2) = coords[node], coords[nb]
            assert abs(x1 - x2) + abs(y1 - y2) == 1, f"Bad link {node}-{nb}"
    assert len(set(coords.values())) == len(graph), "Two lights share a position"
    return coords
 
 
if __name__ == "__main__":
# read the keys in 
    filename = 'input_6.txt'
    lines = [] # list, ordered, changeable, contains dups
    with open(filename) as file:
        while line := file.readline():
            lines.append(line)
    
    lights = {} # set, not ordered, partially changeable, no dups
    for line in lines:
        # the numbers in line indicates lights
        matches = re.findall(r'-?\d*\.?\d+', line)
        counter = 0
        # sort lights out into which is connected to which
        for num in matches:
            light = abs(int(num))
            counter += 1
            # main light
            if counter==1:
                mainLight = light
                if mainLight not in lights:
                    lights[light] = [] 
            # associated lights
            else:
                # does the associated light exist yet?
                if light not in lights:
                    lights[light] = [] 
                lights[light].append(mainLight)
                lights[mainLight].append(light)

    graph = lights  # <-- paste your dictionary of lists here
 
    coords = assign_coordinates(graph, KNOWN)
    for light in sorted(coords):
        print(light, coords[light])
 
    xs, ys = zip(*coords.values())
    print(f"x: {min(xs)} to {max(xs)}, y: {min(ys)} to {max(ys)}")
 