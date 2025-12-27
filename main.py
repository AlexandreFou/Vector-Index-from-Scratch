import pickle

documents = ["doc1", "doc2", "doc3"]
embeddings = [
    [0.1, 0.2, 0.3],
    [0.4, 0.5, 0.6],
    [0.7, 0.8, 0.9]
]

index = []
for i, emb in enumerate(embeddings):
    index.append({
        'id': i,
        'embedding': emb,
        'document': documents[i]    
    })

with open('vector_index.pkl', 'wb') as f:
    pickle.dump(index, f)

with open('vector_index.pkl', 'rb') as f:
    loaded_index = pickle.load(f)

print(loaded_index)