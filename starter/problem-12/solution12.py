list1 = [3, 5, 7, 4, 8, 8]

list2 = [4, 9, 8, 7, 1, 1, 13]

common_elements = list(set(list1) & set(list2))
sum_common = sum(common_elements)
print(f"The common elements are: {common_elements}")
print(f"The sum of common elements is: {sum_common}")