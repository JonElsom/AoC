# -*- coding: utf-8 -*-
"""
Created on Wed Dec  3 09:35:06 2026

@author: Jon
"""  

import re
 
def min_pattern_length(s: str) -> int:
    n = len(s)
    for k in range(1, n + 1):
        ok = True
        for i in range(k):
            seen = None
            for c in s[i::k]:
                if c == '?':
                    continue
                if seen is None:
                    seen = c
                elif seen != c:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return k
    return n  # unreachable: k = n always works
    
# read the barcodes in   
lineCounter = 0
filename = 'input_4c.txt'
attempts = 0
longLine = ''
with open(filename) as file:
    while line := file.readline():
        lineTidied = line.replace('\n','')
        longLine += lineTidied
        lineCounter += 1
        # match strings with only ?s in
        pattern = r'^[?]+$'
        matchFound = re.match(pattern, lineTidied)
        if matchFound:
            #print(line)
            attempts += 1
            continue
        # match strings contain ?s and one other character
        matched = False
        for char in 'roygbv':
            pattern = r'^[' + char + '?]+$'
            matchFound = bool(re.match(pattern, lineTidied))
            if matchFound:
                #print(line)
                attempts += 1
                matched = True
        
        # Anything else
        if matched is False:
            attempts += min_pattern_length(lineTidied)
            
print(longLine)
            
longLineAttempts = min_pattern_length(lineTidied)
                                   
print("Final answer ", attempts)
print("Long Final answer ", longLineAttempts)




         

        



