def is_palindrome(s):

    normalized = ""
    for char in s.lower():
        if char.isalnum():
            normalized += char
    return normalized == normalized[::-1]

def is_palindrome_no_slicing(s):
    normalized = ""
    for char in s.lower():
        if char.isalnum():
            normalized += char

    left = 0
    right = len(normalized) - 1
    while left < right:
        if normalized[left] != normalized[right]:
            return False
        left += 1
        right -= 1
    return True

input_word = input("Enter a word or phrase: ")
result = is_palindrome(input_word)
result_no_slicing = is_palindrome_no_slicing(input_word)
print(f"Is '{input_word}' a palindrome (using slicing)? {result}")
print(f"Is '{input_word}' a palindrome (without slicing)? {result_no_slicing}")