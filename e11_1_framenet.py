import nltk
nltk.download('framenet_v17', quiet=True)
from nltk.corpus import framenet as fn

frame = fn.frame('Abandonment')            # get a frame by its name

print("Frame Name :", frame.name)
print("Definition :", frame.definition[:200], "...")

print("\nFrame Elements (roles):")
for fe_name, fe in frame.FE.items():
    print(f"  {fe_name} ({fe.coreType})")

print("\nLexical Units (words that evoke this frame):")
for lu_name in frame.lexUnit:
    print("  ", lu_name)

# Find which frames a word belongs to
print("\nFrames evoked by the word 'buy':")
for lu in fn.lus(r'^buy\.'):
    print("  ", lu.name, "-->", lu.frame.name)
