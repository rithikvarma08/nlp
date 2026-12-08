import nltk
from nltk.tokenize import word_tokenize

nltk.download('punkt_tab', quiet=True)
nltk.download('averaged_perceptron_tagger_eng', quiet=True)

def thematic_roles(sentence):
    if not sentence.endswith('.'):
        sentence = sentence + '.'      # a full stop helps the POS tagger tag correctly
    words = word_tokenize(sentence)
    tags = nltk.pos_tag(words)

    roles = {}
    verb_found = False
    prev_word = ""

    for word, tag in tags:
        if tag.startswith('VB') and not verb_found:
            roles['Action'] = word                 # the main verb
            verb_found = True
        elif tag.startswith('NN') or tag == 'PRP':
            if not verb_found:
                roles['Agent'] = word              # noun BEFORE the verb = doer
            elif prev_word == 'to':
                roles['Recipient'] = word          # "to Mary" = receiver
            elif prev_word in ('in', 'at', 'on'):
                roles['Location'] = word           # "in Delhi" = place
            elif prev_word == 'with':
                roles['Instrument'] = word         # "with a knife" = tool
            elif 'Theme' not in roles:
                roles['Theme'] = word              # first noun AFTER verb = thing acted on
        if tag not in ('DT', 'JJ'):                # ignore 'a', 'the' and adjectives
            prev_word = word.lower()
    return roles


for s in ["Ram eats mango", "John gave a book to Mary"]:
    print("Sentence:", s)
    print("Thematic Roles:")
    for role, word in thematic_roles(s).items():
        print(f"   {role} : {word}")
    print()
