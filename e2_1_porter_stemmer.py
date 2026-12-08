import nltk
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize

nltk.download('punkt_tab', quiet=True)

text = "The students were studying, playing, and reading books in the library."

stemmer = PorterStemmer()
words = word_tokenize(text)

print("Original Word".ljust(15), "Stemmed Word")
print("-" * 30)
for word in words:
    if word.isalpha():          # skip punctuation like , and .
        print(word.ljust(15), stemmer.stem(word))
