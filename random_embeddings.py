import random

from corpus_and_vocab import vocab

EMBED_DIM = 2

embeddings = {
    word: [random.uniform(-0.5, 0.5) for _ in range(EMBED_DIM)]
    for word in vocab
}
