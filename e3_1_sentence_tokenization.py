import nltk
from nltk.tokenize import sent_tokenize

nltk.download('punkt_tab', quiet=True)

text = ("Natural Language Processing is a branch of Artificial Intelligence. "
        "It enables computers to understand human language. "
        "Sentence tokenization is the process of splitting text into individual sentences. "
        "It is the first step in many NLP applications.")

sentences = sent_tokenize(text)

print("Sentences after Tokenization:")
for i, sentence in enumerate(sentences, start=1):
    print(f"{i}. {sentence}")
