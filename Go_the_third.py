# -*- coding: utf-8 -*-
"""
Created on Wed Dec  3 09:35:06 2026

@author: Jon
"""

import math


def treeOrNotTree(grid, cell):
    try:
        if grid[cell] == '#':
            return True
        return False
    except KeyError:
        return False        
   
# get the grid into a dictionary  
grid = {}   
line_counter = 0
column_counter = 0
filename = 'input_3.txt'
with open(filename) as file:
    while line := file.readline():
        grid_line = line.rstrip()
        line_counter += 1
        column_counter = 0
        for point in grid_line:
          column_counter += 1 
          grid[line_counter, column_counter] = point

# iterate through the grid and find the trees 
trees = {}
for cell in grid:
    if treeOrNotTree(grid, cell):
        trees[cell] = '*'

# iterate through the trees assuming the iteration goes in same order each time
keys = list(trees)  
orderedSquare = []

for firstTreeKey, firstTreeValue in trees.items():
    # iterate up to the first tree then find the second tree
    start1 = keys.index(firstTreeKey)+1
    for secondTree in keys[start1:]:
        # if we know the second tree we should be able to calculate trees 3 and 4
        xa = firstTreeKey[0]
        ya = firstTreeKey[1]
        xb = secondTree[0]
        yb = secondTree[1]
        
        xc1 = xb-(yb-ya)
        yc1 = yb+(xb-xa)
        xd1 = xa-(yb-ya)
        yd1 = ya+(xb-xa)
        xc2 = xb+(yb-ya)
        yc2 = yb-(xb-xa)
        xd2 = xa+(yb-ya)
        yd2 = ya-(xb-xa)
        
        pointc1 = (xc1, yc1)
        pointc2 = (xc2, yc2)
        pointd1 = (xd1, yd1)
        pointd2 = (xd2, yd2)
        
        # have the new points fallen off the grid?
        if 0 < xc1 < line_counter+1 and 0 < yc1 < column_counter+1:
            # test points - all points have to be different
            if firstTreeKey != pointc1 and firstTreeKey != pointd1 and secondTree != pointc1 and secondTree != pointd1 :
                # does trees exist at these points?
                if pointc1 in trees:
                    if pointd1 in trees:
                        square = (firstTreeKey, secondTree, pointc1, pointd1)
                        sortedSquare = sorted(square , key=lambda k: [k[0], k[1]])
                        orderedSquare.append(sortedSquare)

        if 0 < xc2 < line_counter+1 and 0 < yc2 < column_counter+1:
            # test points - all points have to be different
            if firstTreeKey != pointc2 and firstTreeKey != pointd2 and secondTree != pointc2 and secondTree != pointd2 :
                # does trees exist at these points?
                if pointc2 in trees:
                    if pointd2 in trees:
                        square = (firstTreeKey, secondTree, pointc2, pointd2)
                        sortedSquare = sorted(square , key=lambda k: [k[0], k[1]])
                        orderedSquare.append(sortedSquare)

unique = {frozenset(group) for group in orderedSquare}
                       
print("Final answer " + str(len(unique)))



         

        



