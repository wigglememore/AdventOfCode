ex_1 = 'obbvb' #16
ex_2 = 'roygbv' #11
ex_3 = 'vbgyor' #30
ex_4 = 'vvvvvv' #35

#make a really long roygbv? the max it could be is roygbv * the length the instruction list
#start at r, which is roygbv.....[0]
#search for instruction_list[0] in roygbv....., returns roygbv...[3] for example
#move dist = return roygbv... position - initial roygbv... position
#loop

#I feel like it doesn't need all this?
#I can just make a simple rule table (e.g. position y + instruction b = 2, then you start at b)

input_file = 'input.txt'

with open(input_file, 'r') as file:
    instructions = file.read().strip()
    #instructions = ex_4
file.close()

distance_dict = {'r:o': 1, 'r:y': 2, 'r:g': 3, 'r:b': 4, 'r:v': 5, 'r:r': 6,
                'o:y': 1, 'o:g': 2, 'o:b': 3, 'o:v': 4, 'o:o': 6, 'o:r': 5, 
                'y:g': 1, 'y:b': 2, 'y:v': 3, 'y:r': 4, 'y:o': 5, 'y:y': 6,
                'g:b': 1, 'g:v': 2, 'g:r': 3, 'g:o': 4, 'g:y': 5, 'g:g': 6,
                'b:v': 1, 'b:r': 2, 'b:o': 3, 'b:y': 4, 'b:g': 5, 'b:b': 6,
                'v:r': 1, 'v:o': 2, 'v:y': 3, 'v:g': 4, 'v:b': 5, 'v:v': 6}

current_position = 'r'
distance = 0
for instruction in instructions:
    distance += distance_dict.get(f"{current_position}:{instruction}", 0)
    current_position = instruction

print(f"Distance traveled: {distance}")

ex_2_1 = 'rybryb' #32
ex_2_2 = 'vrvbvg' #33
ex_2_3 = 'groovyyoyo' #55
ex_2_4 = 'roygbvroygbvroygbv' #103

#find the number of each instruction in the instruction list
#create a new list instructions_rearranged that is r*number of r's, then v, then b, g, y, o.
#this order will always give the longest distance
#repeat the above for the new instruction list

#instructions = ex_2_4
instructions_rearranged = ''
for instruction in 'rvbgyo':
    instructions_rearranged += instruction * instructions.count(instruction)

current_position = 'r'
distance = 0
for instruction in instructions_rearranged:
    distance += distance_dict.get(f"{current_position}:{instruction}", 0)
    current_position = instruction

print(f"Rearranged distance traveled: {distance}")