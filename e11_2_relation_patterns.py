import re

# Handwritten patterns: (regular expression, relation name)
# ([A-Z]\w+) captures a capitalized word (a name)
patterns = [
    (r"([A-Z]\w+) studies at ([A-Z]\w+)", "studies_at"),
    (r"([A-Z]\w+) works at ([A-Z]\w+)", "works_at"),
    (r"([A-Z]\w+) lives in ([A-Z]\w+)", "lives_in"),
    (r"([A-Z]\w+) is the CEO of ([A-Z]\w+)", "ceo_of"),
    (r"([A-Z]\w+) was born in ([A-Z]\w+)", "born_in"),
]

text = ("Alice studies at Oxford. Bob works at Infosys. Ramesh lives in Chennai. "
        "Pichai is the CEO of Google. Kalam was born in Rameswaram.")

print("Extracted Relations:")
for pattern, relation in patterns:
    for subject, obj in re.findall(pattern, text):
        print(f"{subject} -- {relation} --> {obj}")
