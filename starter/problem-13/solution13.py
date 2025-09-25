dict1 = {'age': 13, 'id': 12, 'address': 'Banani', 'course': 'Python'}

dict2 = {'address': 'Rupnagar', 'id': 25, 'course': 'MERN'}

common_keys = set(dict1.keys()) & set(dict2.keys())

common_items = {}
for key in common_keys:
    common_items[key] = (dict1[key], dict2[key])

print(f"Common keys are: {common_keys} and their values are: {common_items}")