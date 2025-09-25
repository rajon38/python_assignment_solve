def count_vowels(sentence):
    """Count the number of vowels in a given sentence."""
    vowel = 'aeiou'
    count = 0
    sentence_lower = sentence.lower()
    for char in sentence_lower:
        if char in vowel:
            count += 1
    return count

input_sentence = input("Enter a sentence: ")
vowel_count = count_vowels(input_sentence)
print(f"The sentence contains {vowel_count} vowels.")