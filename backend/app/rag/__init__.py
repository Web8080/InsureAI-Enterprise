"""RAG: ingestion, chunking, local hashing embeddings, hybrid retrieval, reranking, citations.
Postgres deployments can swap KnowledgeChunk.embedding JSON for pgvector; interface is unchanged."""
import hashlib, math, re
from collections import Counter
from .. import models

DIM = 128
STOP = set("the a an and or of to in for on is are be with this that your you we our will may if".split())


def tokenize(text):
    return [t for t in re.findall(r"[a-z0-9]+", (text or "").lower()) if t not in STOP and len(t) > 2]


def embed(text):
    """Deterministic hashing embedding (signed feature hashing). Works offline, no API key."""
    vec = [0.0] * DIM
    for tok in tokenize(text):
        h = int(hashlib.md5(tok.encode()).hexdigest(), 16)
        vec[h % DIM] += 1.0 if (h >> 8) % 2 == 0 else -1.0
    norm = math.sqrt(sum(v * v for v in vec)) or 1.0
    return [round(v / norm, 6) for v in vec]


def cosine(a, b):
    if not a or not b:
        return 0.0
    return sum(x * y for x, y in zip(a, b))


def chunk_text(text, size=600, overlap=80):
    text = (text or "").strip()
    if not text:
        return []
    chunks, i = [], 0
    while i < len(text):
        chunks.append(text[i:i + size])
        i += max(1, size - overlap)
    return chunks


def ingest_document(db, title, content, source="policy_wording", product="", section="", allowed_roles=None):
    doc = models.KnowledgeDocument(title=title, content=content, source=source, product=product,
                                   section=section, allowed_roles=allowed_roles or [])
    db.add(doc); db.flush()
    for chunk in chunk_text(content):
        db.add(models.KnowledgeChunk(document_id=doc.id, section=section, text=chunk, embedding=embed(chunk)))
    db.flush()
    return doc


def search(db, query, user=None, product=None, top_k=5):
    """Hybrid keyword + vector retrieval with score-fusion reranking and permission filtering."""
    q_tokens = Counter(tokenize(query))
    q_vec = embed(query)
    chunks = db.query(models.KnowledgeChunk).all()
    docs = {d.id: d for d in db.query(models.KnowledgeDocument).all()}
    role = getattr(user, "role", None)
    scored = []
    for ch in chunks:
        doc = docs.get(ch.document_id)
        if not doc:
            continue
        if doc.allowed_roles and role not in doc.allowed_roles and role != "System Administrator":
            continue
        if product and doc.product and doc.product != product:
            continue
        kw_tokens = Counter(tokenize(ch.text))
        overlap = sum(min(q_tokens[t], kw_tokens.get(t, 0)) for t in q_tokens)
        kw_score = overlap / (sum(q_tokens.values()) or 1)
        vec_score = max(0.0, cosine(q_vec, ch.embedding or []))
        score = 0.55 * kw_score + 0.45 * vec_score
        if score > 0.01:
            scored.append({"document_id": doc.id, "title": doc.title, "section": ch.section or doc.section,
                           "chunk_id": ch.id, "text": ch.text, "score": round(score, 4),
                           "keyword_score": round(kw_score, 4), "vector_score": round(vec_score, 4),
                           "citation": f"{doc.title} [{ch.section or doc.section}] (doc:{doc.id[:8]})"})
    scored.sort(key=lambda x: x["score"], reverse=True)
    return scored[:top_k]
