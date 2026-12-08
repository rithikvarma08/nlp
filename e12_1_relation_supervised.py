from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Labelled training data (sentence, relation)
data = [
    ("John lives in Delhi", "Lives_In"),
    ("Mary resides in London", "Lives_In"),
    ("Ravi stays in Hyderabad", "Lives_In"),
    ("Priya lives in Mumbai", "Lives_In"),
    ("John works at Google", "Works_At"),
    ("Mary is employed by Infosys", "Works_At"),
    ("Ravi works for TCS", "Works_At"),
    ("Priya works at Microsoft", "Works_At"),
    ("John was born in Pune", "Born_In"),
    ("Mary was born in Paris", "Born_In"),
    ("Ravi was born in Warangal", "Born_In"),
]

sentences = [s for s, label in data]
labels = [label for s, label in data]

# Turn sentences into word-count features
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(sentences)

# Train the classifier
model = MultinomialNB()
model.fit(X, labels)

# Predict relation for new sentences
tests = ["Ramesh lives in Chennai", "Sita works at Amazon", "Arjun was born in Delhi"]
for t in tests:
    pred = model.predict(vectorizer.transform([t]))[0]
    print("Sentence:", t)
    print("Predicted Relation:", pred)
    print()
