import re

text = "The students submitted their assignments and books to the teachers. The child carried toys and boxes to the classes."

# Pattern: a whole word that ends with the letter 's'
# \b = word boundary, [a-zA-Z]+ = one or more letters, s = ends with s
pattern = r"\b[a-zA-Z]+s\b"

plural_words = re.findall(pattern, text)

print("Plural words found:")
for word in plural_words:
    print(word)
