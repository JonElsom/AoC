# -*- coding: utf-8 -*-
"""
Created on Wed Dec  3 09:35:06 2026

@author: Jon with help from Claude
""" 

from collections import deque

LIMIT = 9999

def append9(n):
    return 9 if n == 0 else n * 10 + 9

def append3(n):
    return 3 if n == 0 else n * 10 + 3

def mul5(n):
    return n * 5

def mul6(n):
    return n * 6

def mul9(n):
    return n * 9

def div2(n):
    return n // 2               # rounds down for odd numbers

def div3(n):
    return n // 3               # rounds down for odd numbers

def sub1to9(n):
    return int(str(n).replace("1", "9"))

def sub0to4(n):
    return int(str(n).replace("0", "4"))


def octal(n):
    return int(oct(n)[2:])      # e.g. 40 -> 0o50 -> 50

def bksp(n):
    return n // 10              # e.g. 1234 -> 123

def reachable():
    ops = [mul6, sub1to9, append9, append3, sub0to4, octal, bksp, div3, mul5]
    seen = {0}
    queue = deque([0])
    while queue:
        n = queue.popleft()
        for op in ops:
            m = op(n)
            if m <= LIMIT and m not in seen:
                seen.add(m)
                queue.append(m)
    return seen

nums = reachable()
# print(len(nums))   # 8040
# print(sum(nums))   # 35332647

print("Final answer ", sum(nums))


         

        



