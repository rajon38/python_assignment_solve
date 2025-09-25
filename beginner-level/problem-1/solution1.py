import math

def reverse_string(s):
    """Reverses the given string, not using slicing."""
    reversed_s = ""
    for i in range(len(s) - 1, -1, -1):
        reversed_s += s[i]
    return reversed_s
input_string = "bongodev"
result = reverse_string(input_string)
print(f"The reversed string of '{input_string}' is '{result}'.")