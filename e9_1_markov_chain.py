import random

text = "I like natural language processing and I like machine learning"
words = text.lower().split()

# Build the chain: for every word, store the list of words that come after it
chain = {}
for i in range(len(words) - 1):
    current_word = words[i]
    next_word = words[i + 1]
    if current_word not in chain:
        chain[current_word] = []
    chain[current_word].append(next_word)

print("Markov Chain:")
for word, next_words in chain.items():
    print(f"{word} -> {next_words}")

# Transition probabilities from the word 'like'
print("\nTransition probabilities from 'like':")
for nxt in set(chain['like']):
    print(f"P({nxt} | like) = {chain['like'].count(nxt) / len(chain['like']):.2f}")

# Generate new text by randomly following the chain
random.seed(1)                 # fixed seed so output is the same every run
word = "i"
result = [word]
for _ in range(6):
    if word not in chain:      # no next word -> stop
        break
    word = random.choice(chain[word])
    result.append(word)

print("\nGenerated text:", " ".join(result))
