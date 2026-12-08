sentence = input("Enter a sentence: ")
n = int(input("Enter the value of N: "))

words = sentence.split()

# Make N-grams: take n words at a time, sliding one word forward each time
ngrams = []
for i in range(len(words) - n + 1):
    gram = tuple(words[i:i + n])
    ngrams.append(gram)

print(f"{n}-Grams:")
for gram in ngrams:
    print(gram)
