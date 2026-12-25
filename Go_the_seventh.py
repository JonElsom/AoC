# -*- coding: utf-8 -*-
"""
Created on Wed Dec  3 09:35:06 2026

@author: Jon
""" 

import re

def find_nth(haystack: str, needle: str, n: int) -> int:
    start = haystack.find(needle)
    while start >= 0 and n > 1:
        start = haystack.find(needle, start+len(needle))
        n -= 1
    return start


# read the keys in 
filename = 'input_7.txt'
lines = [] # list, ordered, changeable, contains dups
with open(filename) as file:
    while line := file.readline():
        lines.append(line)

# find the points that are known
known = dict() 
points = []

for line in lines:
    # first space indicates point name
    point = line[0:find_nth(line, " ", 0)]
    points.append(point)
    if find_nth(line, "is at", 0) > 1:
        point = line[0:find_nth(line, "is at", 0)-1]
        coord = line[find_nth(line, "is at", 0)+6:]
        xCoord = int(coord[0:find_nth(coord, ",", 0)])
        yCoord = int(coord[find_nth(coord, ",", 0)+1:].rstrip())
        known[point] = (xCoord, yCoord)
        
# find the points that are an absolute distance from a known point
# need to iterate round this a few times to get all points
for i in range(10):
    newKnown = dict()
    counter = 1
    while counter>0:
        #print("Pass1", counter)
        for line in lines:
            if find_nth(line, "from", 0) > 1:       
                pointA = line[0:find_nth(line, "is", 0)-1]
                diff = line[find_nth(line, "is", 0)+3:find_nth(line, "from", 0)-1]
                xDiff = diff[0:find_nth(diff, ",", 0)]
                yDiff = diff[find_nth(diff, ",", 0)+1:].rstrip()
                pointB = line[find_nth(line, "from", 0)+5:].rstrip()
                pattern = '\+'
                xPlusMatchFound = re.match(pattern, xDiff)
                yPlusMatchFound = re.match(pattern, yDiff)
                if pointB in known:
                    if bool(xPlusMatchFound):
                        xCoord = int(known[pointB][0]+int(xDiff[find_nth(xDiff, "+", 0)+1:]))
                    else:
                        xCoord = int(known[pointB][0]-int(xDiff[find_nth(xDiff, "-", 0)+1:]))
                    if bool(yPlusMatchFound):
                        yCoord = int(known[pointB][1]+int(yDiff[find_nth(yDiff, "+", 0)+1:]))
                    else:
                        yCoord = int(known[pointB][1]-int(yDiff[find_nth(yDiff, "-", 0)+1:]))
                    newKnown[pointA] = (xCoord, yCoord)
                if not bool(newKnown):
                    counter = 0
                else:
                    known = known | newKnown
                    newKnown.clear()
                    counter += 1  
        if not bool(newKnown):
            counter = 0
        else:
            known = known | newKnown
            newKnown.clear()
            counter += 1 
            
                
    # find the points between
    newKnown = dict()
    counter = 1
    while counter>0:
        #print("Pass2", counter)
        for line in lines:
            if find_nth(line, "between", 0) > 1:       
                pointA = line[0:find_nth(line, "is", 0)-1]
                pointB = line[find_nth(line, "between", 0)+8:find_nth(line, "and", 0)-1].rstrip()
                pointC = line[find_nth(line, "and", 0)+4:].rstrip()
                #print(pointA, pointB, pointC)
                if pointB in known and pointC in known:
                    xCoord = (known[pointB][0]+known[pointC][0])/2
                    yCoord = (known[pointB][1]+known[pointC][1])/2
                    newKnown[pointA] = (xCoord, yCoord)
                if not bool(newKnown):
                    counter = 0
                else:
                    known = known | newKnown
                    newKnown.clear()
                    counter += 1 
            else:
                continue
        if not bool(newKnown):
            counter = 0
        else:
            known = known | newKnown
            newKnown.clear()
            counter += 1 

unknown = []
for point in points:
    try:
        print(known[point])
    except:
        unknown.append(point)

unknown.sort()        
print(unknown)