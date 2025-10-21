"""
Word Occurrences
Estimate: 25 minutes
Actual:   23 minutes
"""

text = input("Text: ")

word_to_values = {}
words = text.split()
for word in words:
    word = word.lower()
    try:
        word_to_values[word] += 1
    except KeyError:
        word_to_values[word] = 1
max_length = max(len(word) for word in list(word_to_values.keys()))
for word in sorted(word_to_values.keys()):
    print(f"{word:{max_length + 1}}: {word_to_values[word]}")
