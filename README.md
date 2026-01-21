# Toy-Embedding

This repository demonstrates a **minimal word embedding** algorithm implemented **from scratch** in pure Python, with no NumPy, no PyTorch, and no ML libraries.

The goal is learning fundamentals, not performance.

### What This Project Is

- A toy word embedding implementation

- Inspired by the core ideas behind **Word2Vec (Skip-gram + Negative Sampling)**

- Designed to show how embeddings actually work, step by step

- If you want intuition before jumping into neural networks or transformers, this is the right place.

### What Is an Embedding?
An embedding maps discrete symbols (words) into vectors of numbers such that:

- Words used in similar contexts have similar vectors

- Similarity can be measured using distance or dot product

Example: (2D vector)

```terminal
cat → [0.91, 0.83]
dog → [0.88, 0.80]
banana → [0.12, 0.19]
```
### Dataset (Tiny by Design)
We intentionally use a very small corpus:
```
I like cats
I like dogs
I eat bananas
```

### Running code in terminal:
```terminal
python inspect.py
```

### output:
```terminal
I        -> [51287110611211.52, 13549348953256.074]
bananas  -> [-49334090707526.19, -13033479265550.324]
cats     -> [34315233583220.34, 9065662903101.535]
dogs     -> [33808969974454.86, 8931916634792.13]
eat      -> [-25722998458687.996, -6795748734679.932]
like     -> [80995917361637.36, 21398068609366.984]
```