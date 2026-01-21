import random

from helper import add, scale, sub, dot
from random_embeddings import embeddings
from corpus_and_vocab import vocab
from context import pairs

learning_rate = 0.05
epochs = 200

for epoch in range(epochs):
    for target, context in pairs:

        v_t = embeddings[target]
        v_c = embeddings[context]

        # positive update: pull together
        score = dot(v_t, v_c)

        grad = learning_rate

        embeddings[target] = add(v_t, scale(v_c, grad))
        embeddings[context] = add(v_c, scale(v_t, grad))

        # negative sampling (pick random word)
        negative = random.choice(vocab)
        if negative == context:
            continue

        v_n = embeddings[negative]

        # negative update: push apart
        embeddings[target] = sub(embeddings[target], scale(v_n, grad))
        embeddings[negative] = sub(v_n, scale(v_t, grad))
