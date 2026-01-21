from train import embeddings

for word, vec in embeddings.items():
    print(f"{word:8} -> {vec}")