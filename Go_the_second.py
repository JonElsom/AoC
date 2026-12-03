# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 14:18:06 2026

@author: Jon
"""

from collections import Counter

# create the pathway
step = 'roygbv'
pathway = step
for i in range(0, 1000):
    pathway = pathway + step

# get the instructions
filename = 'input_2.txt'
with open(filename) as file:
    while line := file.readline():
        instructions = line.rstrip()
        
#instructions = 'roygbvroygbvroygbv'
        
# rearrange the instructions in step order
count_r = instructions.count('r')
count_o = instructions.count('o')
count_y = instructions.count('y')
count_g = instructions.count('g')
count_b = instructions.count('b')
count_v = instructions.count('v')

new_instructions = ''
for i in range(0, count_r):
    new_instructions = new_instructions + 'r'
for i in range(0, count_v):
    new_instructions = new_instructions + 'v'
for i in range(0, count_b):
    new_instructions = new_instructions + 'b'
for i in range(0, count_g):
    new_instructions = new_instructions + 'g'
for i in range(0, count_y):
    new_instructions = new_instructions + 'y'
for i in range(0, count_o):
    new_instructions = new_instructions + 'o'
print(new_instructions)
        
path_trodden = ''
path_left = pathway
for instruction in new_instructions:
    path_trodden = path_trodden + path_left[:path_left.find(instruction)+1]
    path_left = path_left[path_left.find(instruction)+1:]
   
print(path_trodden)
print(len(path_trodden)+5)


