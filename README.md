# NLP Lab Programs

Python programs covering core Natural Language Processing concepts, organized by lab exercise.

| File | Topic |
| --- | --- |
| `e1_1_plural_words.py` | Plural word handling |
| `e1_2_remove_punctuation.py` | Punctuation removal |
| `e2_1_porter_stemmer.py` | Porter stemming |
| `e2_2_wordnet_lemmatizer.py` | WordNet lemmatization |
| `e2_3_stopword_removal.py` | Stop word removal |
| `e3_1_sentence_tokenization.py` | Sentence tokenization |
| `e3_2_edit_distance.py` | Edit distance |
| `e4_1_ngram_model.py` | N-gram language model |
| `e4_2_add_one_smoothing.py` | Add-one (Laplace) smoothing |
| `e5_1_kneser_ney.py` | Kneser-Ney smoothing |
| `e5_2_naive_bayes.py` | Naive Bayes classification |
| `e6_1_chunking.py` | Chunking |
| `e7_1_hmm_pos_tagger.py` | HMM POS tagging |
| `e7_2_pos_tagging.py` | POS tagging with NLTK |
| `e8_1_named_entity.py` | Named entity recognition |
| `e9_1_markov_chain.py` | Markov chains |
| `e10_1_thematic_role.py` | Thematic roles |
| `e10_2_propbank.py` | PropBank |
| `e11_1_framenet.py` | FrameNet |
| `e11_2_relation_patterns.py` | Relation patterns |
| `e12_1_relation_supervised.py` | Supervised relation extraction |

## Requirements

Most programs use [NLTK](https://www.nltk.org/):

```bash
pip install nltk
```

Some scripts also require the NLTK data packages, e.g.:

```python
import nltk
nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("wordnet")
nltk.download("stopwords")
nltk.download("averaged_perceptron_tagger")
nltk.download("maxent_ne_chunker")
nltk.download("words")
```
