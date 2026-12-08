# A small PropBank-style dictionary: each verb sense (roleset) and its numbered arguments
propbank = {
    "eat":  {"roleset": "eat.01",  "ARG0": "eater",  "ARG1": "food"},
    "buy":  {"roleset": "buy.01",  "ARG0": "buyer",  "ARG1": "thing bought"},
    "give": {"roleset": "give.01", "ARG0": "giver",  "ARG1": "thing given", "ARG2": "receiver"},
    "read": {"roleset": "read.01", "ARG0": "reader", "ARG1": "thing read"},
}

# Base form of verbs found in sentences
verb_forms = {"eats": "eat", "ate": "eat", "bought": "buy", "buys": "buy",
              "gave": "give", "gives": "give", "reads": "read"}

def label_sentence(sentence):
    words = sentence.replace(".", "").split()
    for i, w in enumerate(words):
        base = verb_forms.get(w.lower(), w.lower())
        if base in propbank:
            frame = propbank[base]
            print("Sentence :", sentence)
            print("Predicate:", w, f"({frame['roleset']})")
            print(f"  ARG0 ({frame['ARG0']}) : {' '.join(words[:i])}")   # words before verb
            after = words[i + 1:]
            if "to" in after and "ARG2" in frame:                        # "to X" = ARG2
                t = after.index("to")
                print(f"  ARG1 ({frame['ARG1']}) : {' '.join(after[:t])}")
                print(f"  ARG2 ({frame['ARG2']}) : {' '.join(after[t + 1:])}")
            else:
                print(f"  ARG1 ({frame['ARG1']}) : {' '.join(after)}")
            print()
            return
    print("Sentence :", sentence, "--> no known verb found\n")


label_sentence("Ram eats a mango.")
label_sentence("John gave a book to Mary.")
label_sentence("Sita bought new shoes.")
