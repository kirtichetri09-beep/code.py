# Original nested tuple of subjects
nested_tuple = (
    ("Python for Data Science", 301),
    ("Operating System", 302),
    ("Scala for Data Science", 303)
)

# Sorting the nested tuple by subject code (index 1)
sorted_subjects = sorted(nested_tuple, key=lambda x: x[1])

# Display the sorted result
print("Sorted Subjects:")
for subject in sorted_subjects:
    print(f"Subject Name: {subject[0]}, Code: {subject[1]}")
