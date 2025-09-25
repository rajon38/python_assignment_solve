data_list = [13, 24, 'Karim', {'name': 'guru'}, 45, 17]
clean_numbers = []
for item in data_list:
    if isinstance(item,(int,float)):
        clean_numbers.append(item)
print(f"The list of numbers is: {clean_numbers}")