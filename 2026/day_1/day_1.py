input_file = 'input.txt'

instance_dict = {}

with open(input_file, 'r') as file:
    for line in file:
        if int(line.strip()) not in instance_dict:
            instance_dict[int(line.strip())] = 1
        else:
            instance_dict[int(line.strip())] += 1
file.close()

values = list(instance_dict.values())

max1 = max(values)
values.remove(max1)
max2 = max(values)
values.remove(max2)
max3 = max(values)

val1 = list(instance_dict.keys())[list(instance_dict.values()).index(max1)]
new_dict = instance_dict.pop(val1)
val2 = list(instance_dict.keys())[list(instance_dict.values()).index(max2)]
new_dict = instance_dict.pop(val2)
val3 = list(instance_dict.keys())[list(instance_dict.values()).index(max3)]
new_dict = instance_dict.pop(val3)

product_of_three_most_common_IDs = val1 * val2 * val3

print(product_of_three_most_common_IDs)




instance_dict = {}

with open(input_file, 'r') as file:
    for line in file:
        if int(line.strip()) not in instance_dict:
            instance_dict[int(line.strip())] = 1
        else:
            instance_dict[int(line.strip())] += 1
file.close()

values = list(instance_dict.values())

min1 = min(values)
values.remove(min1)
min2 = min(values)
values.remove(min2)
min3 = min(values)

val1 = list(instance_dict.keys())[list(instance_dict.values()).index(min1)]
new_dict = instance_dict.pop(val1)
val2 = list(instance_dict.keys())[list(instance_dict.values()).index(min2)]
new_dict = instance_dict.pop(val2)
val3 = list(instance_dict.keys())[list(instance_dict.values()).index(min3)]
new_dict = instance_dict.pop(val3)

product_of_three_least_common_IDs = val1 * val2 * val3

print(product_of_three_least_common_IDs)
