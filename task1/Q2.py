# Q2: Student Marks Analysis (no loops or functions used)

marks_list = [78, 35, 92, 40, 61]
marks_tuple = tuple(marks_list)
print("List :", marks_list, type(marks_list))
print("Tuple:", marks_tuple, type(marks_tuple))
print("Highest mark:", max(marks_list))
print("Lowest mark :", min(marks_list))
passed = ((marks_list[0] >= 40) + (marks_list[1] >= 40) +
          (marks_list[2] >= 40) + (marks_list[3] >= 40) +
          (marks_list[4] >= 40))
print("Students scoring at least 40:", passed)
all_valid = min(marks_list) >= 0 and max(marks_list) <= 100
print("All marks within 0-100:", all_valid)
marks_list[1] = 45
print("List after change:", marks_list)

