from nltk.tag import hmm

# Step 1: Training data - sentences where every word already has its correct tag
train_data = [
    [("The", "DET"), ("cat", "NOUN"), ("sat", "VERB"), ("on", "ADP"), ("a", "DET"), ("chair", "NOUN")],
    [("The", "DET"), ("dog", "NOUN"), ("slept", "VERB"), ("on", "ADP"), ("the", "DET"), ("mat", "NOUN")],
    [("A", "DET"), ("boy", "NOUN"), ("sat", "VERB"), ("near", "ADP"), ("the", "DET"), ("door", "NOUN")],
    [("The", "DET"), ("girl", "NOUN"), ("ran", "VERB"), ("to", "ADP"), ("the", "DET"), ("park", "NOUN")],
    [("A", "DET"), ("cat", "NOUN"), ("ate", "VERB"), ("the", "DET"), ("fish", "NOUN")],
    [("The", "DET"), ("mat", "NOUN"), ("is", "VERB"), ("on", "ADP"), ("the", "DET"), ("floor", "NOUN")],
]

# Step 2: Train the HMM
# It learns  - transition probability : P(next tag | current tag)  e.g. P(NOUN | DET)
#            - emission probability   : P(word | tag)              e.g. P(cat | NOUN)
trainer = hmm.HiddenMarkovModelTrainer()
hmm_tagger = trainer.train_supervised(train_data)

# Step 3: Tag a new sentence (uses the Viterbi algorithm internally)
sentence = "The cat sat on the mat"
words = sentence.split()
tags = hmm_tagger.tag(words)

print("Part-of-Speech Tags:")
for word, tag in tags:
    print(f"{word} --> {tag}")

# Step 4: Check accuracy on a test sentence with known tags
test_data = [[("The", "DET"), ("dog", "NOUN"), ("sat", "VERB"), ("on", "ADP"), ("the", "DET"), ("floor", "NOUN")]]
print("\nAccuracy on test sentence:", hmm_tagger.accuracy(test_data))
