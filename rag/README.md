# RAG

Implementation: `backend/app/rag/__init__.py`. Ingestion, chunking, deterministic local
hashing embeddings (stored as JSON so SQLite works, pgvector-ready interface on Postgres),
hybrid keyword plus vector retrieval, score-fusion reranking, permission filtering by role,
and citations carrying document id and section. Endpoints: `POST /api/v1/ai/rag/search`,
`POST /api/v1/ai/rag/ingest`.
