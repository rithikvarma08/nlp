import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

nltk.download('punkt_tab', quiet=True)
nltk.download('stopwords', quiet=True)

text = ("Natural Language Processing is a branch of Artificial Intelligence that deals "
        "with the interaction between computers and humans using natural language.")

stop_words = set(stopwords.words('english'))
words = word_tokenize(text)

removed = []    # stop words we found
filtered = []   # important words we keep

for word in words:
    if not word.isalpha():
        continue                      # skip punctuation
    if word.lower() in stop_words:
        removed.append(word)
    else:
        filtered.append(word)

print("Stop words removed :", ", ".join(removed))
print("Words after removal:", " ".join(filtered))
