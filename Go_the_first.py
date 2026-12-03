# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 14:18:06 2026

@author: Jon
"""
from collections import Counter
# create list of items
myList = []
filename = 'input_1.txt'
with open(filename) as file:
    while line := file.readline():
        # print(line.rstrip())
        myList.append(line.rstrip())
ctr = Counter(myList)
#common = ctr.most_common(3)
common = ctr.most_common()
print(common)

# other stuff for now
#from aocd.models import Puzzle
#puzzle = Puzzle(year=2026, day=1)

#import pytest

#@pytest.fixture

#from aocd import submit
#submit(my_answer, part="a", day=1, year=2026)
