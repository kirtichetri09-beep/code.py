# a. Create a tuple with 5 different elements and print it
t = (15, 25, 35, 45, 55)
print("a) Tuple:", t)

# b. Access first and last elements using indexing
print("b) First element:", t[0])
print("   Last element:", t[-1])

# c. Slice a tuple and print the middle 3 elements
print("c) Middle 3 elements:", t[1:4])

# d. Concatenate two tuples
t1 = (11, 22, 33)
t2 = (44, 55, 66)
result = t1 + t2
print("d) Concatenated Tuple:", result)

# e. Reverse a tuple using slicing
print("e) Reversed Tuple:", t[::-1])

# f. Count occurrences of an element
t3 = (5, 8, 5, 12, 5, 18)
print("f) Count of 5:", t3.count(5))

# g. Find index of a specific element
print("g) Index of 12:", t3.index(12))

# h. Check if an element exists in a tuple
element = 18
if element in t3:
    print("h)", element, "exists in tuple")
else:
    print("h)", element, "does not exist")

# i. Convert a list to a tuple
lst = [500, 600, 700]
tuple_from_list = tuple(lst)
print("i) Tuple from List:", tuple_from_list)

# j. Sort a tuple of numbers in ascending order
num_tuple = (95, 25, 75, 15, 55)
sorted_tuple = tuple(sorted(num_tuple))
print("j) Sorted Tuple:", sorted_tuple)

# k. Repeat a tuple 3 times using * operator
print("k) Tuple repeated 3 times:", t1 * 3)

# l. Check tuple immutability
subject = ("Machine Learning", 401)

try:
    subject[1] = 999
except TypeError as e:
    print("l) Tuple is immutable! Error:", e)
