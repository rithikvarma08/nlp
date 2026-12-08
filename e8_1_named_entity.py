import nltk
from nltk.tokenize import word_tokenize

nltk.download('punkt_tab', quiet=True)
nltk.download('averaged_perceptron_tagger_eng', quiet=True)
nltk.download('maxent_ne_chunker_tab', quiet=True)
nltk.download('words', quiet=True)

text = "Sundar Pichai is the CEO of Google."

words = word_tokenize(text)          # step 1: split into words
tags = nltk.pos_tag(words)           # step 2: POS tags
tree = nltk.ne_chunk(tags)           # step 3: find named entities

print("Named Entities:", tree)

print("\nOnly the entities:")
for chunk in tree:
    if hasattr(chunk, 'label'):      # entity chunks have a label
        name = " ".join(word for word, tag in chunk.leaves())
        print(f"{name} --> {chunk.label()}")
