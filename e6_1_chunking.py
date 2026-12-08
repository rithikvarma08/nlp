import nltk
from nltk.tokenize import word_tokenize

nltk.download('punkt_tab', quiet=True)
nltk.download('averaged_perceptron_tagger_eng', quiet=True)

text = "The quick brown fox jumps over the lazy dog."

words = word_tokenize(text)
tagged = nltk.pos_tag(words)

# Grammar rules for chunks
grammar = r"""
NP: {<DT>?<JJ.*>*<NN.*>+}    # Noun Phrase: optional determiner, adjectives, nouns
VP: {<VB.*>}                 # Verb Phrase: any verb
PP: {<IN>}                   # Prepositional Phrase: preposition
"""

parser = nltk.RegexpParser(grammar)
tree = parser.parse(tagged)

print("POS tags:", tagged)
print("\nChunks:")
for subtree in tree.subtrees():
    if subtree.label() != 'S':     # skip the whole sentence tree
        words_tags = " ".join(f"{w}/{t}" for w, t in subtree.leaves())
        print(f"({subtree.label()} {words_tags})")
