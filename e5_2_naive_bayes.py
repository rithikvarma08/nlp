from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Small training data: sentences with their labels
train_texts = [
    "I love this movie", "This film is great", "What an amazing story",
    "The acting was wonderful", "Really good and fun movie",
    "I hate this movie", "This film is terrible", "What a boring story",
    "The acting was awful", "Really bad and waste of time"
]
train_labels = ["Positive"] * 5 + ["Negative"] * 5

# Convert text into word-count numbers
vectorizer = CountVectorizer()
X_train = vectorizer.fit_transform(train_texts)

# Train Naive Bayes classifier
model = MultinomialNB()
model.fit(X_train, train_labels)

# Test with new sentence
test_text = "This movie is amazing"
X_test = vectorizer.transform([test_text])
prediction = model.predict(X_test)[0]

print("Input Text:", test_text)
print("Predicted Sentiment:", prediction)
