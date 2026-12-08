text = "I like natural language processing and i like machine learning"

words = text.lower().split()

# Count each word (unigram counts)
word_count = {}
for w in words:
    word_count[w] = word_count.get(w, 0) + 1

# Count each pair of neighbouring words (bigram counts)
bigram_count = {}
for i in range(len(words) - 1):
    pair = (words[i], words[i + 1])
    bigram_count[pair] = bigram_count.get(pair, 0) + 1

V = len(word_count)   # vocabulary size = number of unique words

print("Add-One Smoothed Bigram Probabilities:\n")
for (w1, w2), c in bigram_count.items():
    # Laplace formula: (count(w1 w2) + 1) / (count(w1) + V)
    prob = (c + 1) / (word_count[w1] + V)
    print(f"P({w2}|{w1}) = ({c}+1)/({word_count[w1]}+{V}) = {prob:.4f}")

# An unseen bigram also gets a small probability instead of zero
print(f"\nUnseen example P(learning|i) = (0+1)/({word_count['i']}+{V}) = {1 / (word_count['i'] + V):.4f}")
