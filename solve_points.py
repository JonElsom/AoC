# -*- coding: utf-8 -*-
"""
Created on Fri Dec 25 07:17:41 2026

@author: Jon
"""
"""Solve the point grid.  Usage: python solve_points.py instructions.txt X [MORE_NAMES]
 
"between" is treated as the exact midpoint. Every instruction is a linear
equation, so they are solved together (exact arithmetic, no rounding)."""
import re, sys
from fractions import Fraction
 
AT      = re.compile(r"(\w+) is at (\d+),(\d+)$")
FROM    = re.compile(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)$")
BETWEEN = re.compile(r"(\w+) is between (\w+) and (\w+)$")
 
def parse(lines):
    """Yield (coefficients, [x, y]) meaning sum(coef * point) = [x, y]."""
    for line in filter(None, map(str.strip, lines)):
        coeffs = {}
        def add(name, c):
            coeffs[name] = coeffs.get(name, 0) + Fraction(c)
        if m := AT.match(line):
            add(m[1], 1); rhs = [int(m[2]), int(m[3])]
        elif m := FROM.match(line):
            add(m[1], 1); add(m[4], -1); rhs = [int(m[2]), int(m[3])]
        elif m := BETWEEN.match(line):
            add(m[1], 2); add(m[2], -1); add(m[3], -1); rhs = [0, 0]
        else:
            raise ValueError(f"Can't read line: {line!r}")
        yield coeffs, [Fraction(v) for v in rhs]
 
def subtract(row, rhs, factor, prow, prhs):
    for k, v in prow.items():
        row[k] = row.get(k, 0) - factor * v
        if not row[k]:
            del row[k]
    rhs[0] -= factor * prhs[0]
    rhs[1] -= factor * prhs[1]
 
def solve(equations):
    pivots = {}                       # name -> (row, rhs), kept fully reduced
    for row, rhs in equations:
        for name in [n for n in row if n in pivots]:
            if name in row:
                subtract(row, rhs, row[name], *pivots[name])
        if not row:
            if any(rhs):
                print("Warning: contradictory instruction, off by", *map(float, rhs))
            continue
        name = next(iter(row))
        scale = row[name]
        row = {k: v / scale for k, v in row.items()}
        rhs = [v / scale for v in rhs]
        for other_row, other_rhs in pivots.values():
            if name in other_row:
                subtract(other_row, other_rhs, other_row[name], row, rhs)
        pivots[name] = (row, rhs)
    return {n: tuple(rhs) for n, (row, rhs) in pivots.items() if len(row) == 1}
 
if __name__ == "__main__":
    with open(sys.argv[1]) as f:
        points = solve(parse(f))
    for name in sys.argv[2:] or ["X"]:
        if name in points:
            print(name, "is at", ",".join(f"{float(v):g}" for v in points[name]))
        else:
            print(name, "cannot be determined from these instructions")
 