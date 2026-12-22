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

edges = set()
corners = set()
middles = set()

for light in lights:
    if len(lights[light])==2:
        corners.add(light)
    elif len(lights[light])==3:
        edges.add(light)
    else:
        middles.add(light)
        
checked = edges.union(corners)
levelCount = 0
tempChecked = set()
while True:
    levelCount += 1
    for light in checked:
        for candidate in lights[light]:
            if candidate in middles:
                if candidate not in checked:
                    tempChecked.add(candidate)
    checked = checked.union(tempChecked)
    remainder = middles.difference(checked)
    #print("Level", levelCount, len(remainder) )
    tempChecked.clear()
    if len(remainder) == 1:
        print("remainder", remainder)
        break


         

        



