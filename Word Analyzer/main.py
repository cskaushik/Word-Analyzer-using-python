sentence = input("Enter a sentence: ")

words = sentence.split()
word_count = len(words)

character_count = len(sentence.replace(" ", ""))

vowel_count = 0
consonant_count = 0

for letter in sentence:
    if letter.isalpha():
        if letter.lower() in "aeiou":
            vowel_count += 1
        else:
            consonant_count += 1

print("Word count:", word_count)
print("Character count (excluding spaces):", character_count)
print("Vowel count:", vowel_count)
print("Consonant count:", consonant_count)
