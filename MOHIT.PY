# Demonstrating common tuple operations

# Sample tuples
tuple1 = (10, 20, 30, 40, 50)
tuple2 = ('a', 'b', 'c')

# a) Slicing
print("Original tuple1:", tuple1)
print("Slice tuple1[1:4]:", tuple1[1:4])   # elements from index 1 to 3
print("Slice tuple1[:3]:", tuple1[:3])     # first three elements
print("Slice tuple1[-2:]:", tuple1[-2:])   # last two elements

# b) Concatenation
concat_tuple = tuple1 + tuple2
print("Concatenated tuple:", concat_tuple)

# c) Built-in functions
print("Length of tuple1:", len(tuple1))
print("Max of tuple1:", max(tuple1))
print("Min of tuple1:", min(tuple1))
