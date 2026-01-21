from corpus_and_vocab import sentences

pairs = []

for sentence in sentences:
    for i, word in enumerate(sentence):
        if i > 0:
            pairs.append((word, sentence[i-1]))
        if i < len(sentence) - 1:
            pairs.append((word, sentence[i+1]))

# print(pairs)
