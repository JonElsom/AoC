# -*- coding: utf-8 -*-
"""
Created on Wed Dec  3 09:35:06 2026

@author: Jon
""" 

import re

# read the instructions in 
filename = 'input_8.txt'
lines = [] # list, ordered, changeable, contains dups
with open(filename) as file:
    while line := file.readline():
        lines.append(line)

for line in lines:
    pattern = "Seed: "
    matchFound = re.match(pattern, line)
    if matchFound:
        seed = line[6:].rstrip()
    pattern = "Password start: "
    matchFound = re.match(pattern, line)
    if matchFound:
        pswdStart = int(line[16:].rstrip())
    pattern = "Password length: "
    matchFound = re.match(pattern, line)
    if matchFound:
        pswdLength = int(line[17:].rstrip())
        
pswdStart  += 100000000000000
        
newSeed = seed
stepCounter = 0
stepLength = 1
while True:
    # step 1
    #seedAddn = "".join(reversed(newSeed[stepCounter:stepLength]))
    seedAddn = newSeed[stepCounter:stepLength][::-1]
    newSeed += seedAddn
    if len(newSeed) >= (pswdStart + pswdLength):
        break
    stepCounter += 1
    stepLength += 2
    
finalPswd = newSeed[pswdStart-1:(pswdStart + pswdLength)-1]
print("finalPswd", finalPswd)
        


        