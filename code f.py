# a. Find the largest number in a list
numbers = [12, 78, 45, 99, 34]
print("a) Largest Number:", max(numbers))

# b. Remove duplicates from a list
list1 = [7, 8, 8, 9, 10, 10, 11]
unique_list = list(set(list1))
print("b) List without duplicates:", unique_list)

# c. Count even numbers in a list
nums = [10, 15, 20, 25, 30, 35, 40]
count = 0

for n in nums:
    if n % 2 == 0:
        count += 1

print("c) Number of even elements:", count)

# d. Input 5 numbers and store them in a list
num_list = []

for i in range(5):
    num = int(input(f"Enter number {i+1}: "))
    num_list.append(num)

print("d) List entered by user:", num_list)

# e. Function to calculate average
def average(lst):
    return sum(lst) / len(lst)

sample = [15, 25, 35, 45, 55]
print("e) Average:", average(sample))

# f. Convert string into list of characters
text = "Science"
char_list = list(text)
print("f) Character List:", char_list)

# g. Join list elements into a single string
words = ["Data", "Science", "with", "Python"]
joined = " ".join(words)
print("g) Joined String:", joined)
