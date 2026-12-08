text = "the cat sat on the mat and the cat slept"
words = text.split()
d = 0.75   # discount value

# Count bigrams
bigram_count = {}
for i in range(len(words) - 1):
    pair = (words[i], words[i + 1])
    bigram_count[pair] = bigram_count.get(pair, 0) + 1

unique_bigrams = list(bigram_count.keys())
total_unique = len(unique_bigrams)

def count_as_first(w):
    # how many times w appears as the FIRST word of a bigram
    return sum(c for (a, b), c in bigram_count.items() if a == w)

def words_after(w):
    # how many DIFFERENT words come after w
    return len([1 for (a, b) in unique_bigrams if a == w])

def words_before(w):
    # how many DIFFERENT words come before w
    return len([1 for (a, b) in unique_bigrams if b == w])

def kneser_ney(w1, w2):
    c = bigram_count.get((w1, w2), 0)
    first = count_as_first(w1)
    discounted = max(c - d, 0) / first              # part 1: discounted count
    lam = (d / first) * words_after(w1)             # part 2: leftover weight
    p_cont = words_before(w2) / total_unique        # part 3: continuation prob
    return discounted + lam * p_cont

print("Kneser-Ney Smoothed Bigram Probabilities:")
for (w1, w2) in unique_bigrams:
    print(f"P({w2}|{w1}) = {kneser_ney(w1, w2):.4f}")
