import string

text = "Hello! Welcome to NLP, 2026. Let's learn: tokenization, text-processing & parsing."

# Step 1: Replace '-' with a space so "text-processing" becomes two words
text = text.replace("-", " ")

# Step 2: Remove every punctuation / special character
clean_text = ""
for ch in text:
    if ch not in string.punctuation:
        clean_text = clean_text + ch

# Step 3: Split the clean text into words
words = clean_text.split()

print("Words after removing punctuation:")
for word in words:
    print(word)
