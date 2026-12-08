import nltk
from nltk.tokenize import word_tokenize

nltk.download('punkt_tab', quiet=True)
nltk.download('averaged_perceptron_tagger_eng', quiet=True)

sentence = "The quick brown fox jumps over the lazy dog."

words = word_tokenize(sentence)
tags = nltk.pos_tag(words)      # pre-trained tagger from NLTK

print("Part-of-Speech Tags:")
for word, tag in tags:
    print(f"{word} --> {tag}")
