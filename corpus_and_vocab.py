
corpus = [
    "I like cats",
    "I like dogs",
    "I eat bananas"
]

# tokenize !!!
sentences = [sen.split() for sen in corpus]
# print(sentences)

# build vocabulary
vocab = sorted(set(word for s in sentences for word in s))
word_to_id = {w: i for i, w in enumerate(vocab)}
id_to_word = {i: w for w, i in word_to_id.items()}

# print(vocab)