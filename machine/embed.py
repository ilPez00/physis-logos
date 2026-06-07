import numpy as np

def embed_token(token, config):
    dim = config.get('embed_dim', 64)
    rng = np.random.RandomState(hash(token.surface) & 0xFFFFFFFF)
    vec = rng.randn(dim) * 0.1
    vec = vec / (np.linalg.norm(vec) + 1e-10)
    return vec

def embed_text(tokens, config):
    vecs = [embed_token(t, config) for t in tokens]
    if not vecs:
        return np.zeros(config.get('embed_dim', 64))
    return np.mean(vecs, axis=0)

def similarity(a, b):
    a_norm = a / (np.linalg.norm(a) + 1e-10)
    b_norm = b / (np.linalg.norm(b) + 1e-10)
    return float(np.dot(a_norm, b_norm))

def closest(query_vec, corpus_vecs, top_k=5):
    sims = [(similarity(query_vec, vec), idx) for idx, vec in enumerate(corpus_vecs)]
    sims.sort(reverse=True)
    return sims[:top_k]
