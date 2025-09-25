def find_elder(age1, age2):
    if age1 > age2:
        return f"Brother 1 is elder (age: {age1})."
    elif age2 > age1:
        return f"Brother 2 is elder (age: {age2})."
    else:
        return "Both brothers are of the same age."

input_age1 = int(input("Enter the age of Brother 1: "))
input_age2 = int(input("Enter the age of Brother 2: "))
result = find_elder(input_age1, input_age2)
print(result)