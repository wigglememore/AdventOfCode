#can't forget that you could get more than one square from each position
#do we need to read into an array?  or maybe just a list of string?

#loop through each position
    #if there is a ., continue
    #if there is a #, note the position
    #loop through the number of remaining columns
        #if there is a ., continue
        #if there is a #, note the distance
            #check for the bottom two corners of the square, if they are valid positions
            #if there is, add to the square count, continue to the next column loop
            #if there isn't, continue to the next position loop

input_file = 'input.txt'

tree_map = []

with open(input_file, 'r') as file:
    for line in file:
        tree_map.append(line.strip())
file.close()

squares = 0
columns = len(tree_map[0])

for row_num, row in enumerate(tree_map):
    for col_num, tree in enumerate(row):
        #print(f"Position ({row_num}, {col_num}): {position}")
        if tree == '.':
            continue
        else: #tree == '#'
            #loop across the remaining columns to find another #
            for next_col_num in range(col_num + 1, columns):
                if row[next_col_num] == '.':
                    continue
                else: #row[next_col_num] == '#'
                    square_distance = next_col_num - col_num
                    #check for the bottom two of the square, if the square would be valid
                    if row_num + square_distance < len(tree_map):
                        if tree_map[row_num + square_distance][col_num] == '#' and tree_map[row_num + square_distance][next_col_num] == '#':
                            squares += 1
                            #print(f"Found square at ({row_num}, {col_num}), ({row_num}, {next_col_num}), ({row_num + square_distance}, {col_num}), ({row_num + square_distance}, {next_col_num})")
                            pass
            
print(f"Number of aligned squares: {squares}")

#part two
#loop through each position
    #if there is a ., continue
    #if there is a #, note the position
    #loop through the remaining positions in the table which could lead to a valid square
    #which are: diagonally (ish) and to the right? - need to check
        #if there is a ., continue
        #if there is a #, note the vector
            #check for the bottom two corners of the square, if they are valid positions
            #if there is, add to the square count, continue to the next column loop
            #if there isn't, continue to the next position loop

squares = 0
for col_num, tree in enumerate(row):
    for row_num, row in enumerate(tree_map):
        #print(f"Position ({row_num}, {col_num}): {position}")
        #can't start a valid square fromt the last column or last row
        if col_num == len(row) - 1 or row_num == len(tree_map) - 1:
            continue
        if tree_map[row_num][col_num] == '.':
            continue
        else: #tree == '#'
            #loop through the remaining positions in the table which could lead to a valid square
            for second_corner_col_num in range(col_num + 1, len(tree_map[0])):
                for second_corner_row_num in range(row_num, len(tree_map) - 1):    
                    if tree_map[second_corner_row_num][second_corner_col_num] == '.':
                        continue
                    else: #will be a tree (#)
                        square_vector = (second_corner_col_num - col_num, second_corner_row_num - row_num)
                        #check if the square is valid from this position
                        exp1 = square_vector[1] > col_num #check bottom left isn't off the left side
                        exp2 = square_vector[0] > len(tree_map) - (second_corner_row_num + 1) #check bottom right isn't off the bottom
                        if  exp1 or exp2:
                            continue
                        #check the bottom two corners of the square, 
                        if tree_map[row_num + square_vector[0]][col_num - square_vector[1]] == '#' and tree_map[second_corner_row_num + square_vector[0]][second_corner_col_num - square_vector[1]] == '#':
                            squares += 1
                            pass
            
print(f"Number of total (aligned and non-aligned) squares: {squares}")
