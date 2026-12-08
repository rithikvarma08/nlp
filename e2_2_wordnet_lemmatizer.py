import nltk
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize

nltk.download('punkt_tab', quiet=True)
nltk.download('wordnet', quiet=True)
nltk.download('averaged_perceptron_tagger_eng', quiet=True)

text = "The children are playing with the toys and the cats are chasing the mice."

lemmatizer = WordNetLemmatizer()
words = word_tokenize(text)
tagged = nltk.pos_tag(words)        # gives (word, POS tag) pairs

# Convert NLTK tag to WordNet tag: verb = 'v', adjective = 'a', adverb = 'r', else noun = 'n'
def get_wordnet_pos(tag):
    if tag.startswith('V'):
        return 'v'
    elif tag.startswith('J'):
        return 'a'
    elif tag.startswith('R'):
        return 'r'
    else:
        return 'n'

print("Original Word".ljust(15), "Lemmatized Word")
print("-" * 30)
for word, tag in tagged:
    if word.isalpha():
        lemma = lemmatizer.lemmatize(word, get_wordnet_pos(tag))
        print(word.ljust(15), lemma)
