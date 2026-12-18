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

def doMultiplication(runningTotal, multiplier):
    return runningTotal*multiplier

def doDivide(runningTotal, divisor):
    return int(runningTotal/divisor)

def doReplace(runningTotal, target, replacement):
    return int(str(runningTotal).replace(str(target), str(replacement)))

def doOct(runningTotal):
    octal = oct(runningTotal)
    return int(str(octal)[2:len(str(octal))])

def doAppend(runningTotal, appNumber):
    if runningTotal == 0:
        return appNumber
    else:
        return int(str(runningTotal) + str(appNumber))
        
def doBksp(runningTotal):
    runningTotalStr = str(runningTotal)
    if len(runningTotalStr) == 1:
        return 0
    else:
        return int(runningTotalStr[0:len(runningTotalStr)-1])
    return runningTotal

def doKey(key,totalOfNumbers):
    #multiplication      
    if key.startswith('*'):
        multiplier = int(key[1:])
        totalOfNumbers = doMultiplication(totalOfNumbers, multiplier)
        print("Multiplying by ", multiplier, totalOfNumbers)
        
    #divison      
    if key.startswith('/'):
        multiplier = int(key[1:])
        totalOfNumbers = doDivide(totalOfNumbers, multiplier)
        print("Dividing by ", multiplier, totalOfNumbers)
        
    # append
    pattern = r'^[0-9]+$'
    matchFound = re.match(pattern, key)
    if matchFound:
        appenditure = int(key)
        totalOfNumbers = doAppend(totalOfNumbers, appenditure)
        print("Appending", appenditure, totalOfNumbers)
      
    # replacement
    symbolPosition = find_nth(key, '->', 1)
    if symbolPosition>0:
        target = int(key[:symbolPosition])
        replacement = int(key[symbolPosition+2:])
        totalOfNumbers = doReplace(totalOfNumbers, target, replacement)
        print("Replacing", target, replacement, totalOfNumbers)
   
    if key == 'oct':
       totalOfNumbers = doOct(totalOfNumbers)
       print("Oct",  totalOfNumbers)
       
    if key == 'bksp':
      totalOfNumbers = doBksp(totalOfNumbers)
      print("Bksp",  totalOfNumbers) 
      
    return totalOfNumbers


# read the keys in   
keyCounter = 0
filename = 'input_5a.txt'
totalOfNumbers = 0
position = 0
startingPoint = 0
keys = {}
numbers1 = set()
with open(filename) as file:
    while line := file.readline():
        while True:
            if position >= len(line):
                break
            keyCounter += 1
            keys[keyCounter] = line[find_nth(line, '[', keyCounter)+1: find_nth(line, ']',keyCounter)]
            position = find_nth(line, ']',keyCounter)+1

# iterate through the keys, identify each and extract the numeric parts  
# do single keys only to start with
for key in keys.values():
    numbers1.add(doKey(key, totalOfNumbers))
    
# for each value achieved through one key do it again for all possible two key values
numbers2 = set()
for i in numbers1:
    for key in keys.values():
        numbers2.add(doKey(key, i))
        
numbersLast = numbers1.union(numbers2)

# for each value achieved through one key do it again for all possible two key values
numbers3 = set()
for i in numbers2:
    for key in keys.values():
        numbers3.add(doKey(key, i))
        
numbersLast = numbers1.union(numbers3)
      
# find total of possible numbers
runningTotal = 0
for i in numbersLast:
    runningTotal += i

# add 0 value for no keys used assuming not there already
if 0 not in numbersLast:
    runningTotal += 1
print("Final answer ", numbersLast, runningTotal)



         

        



