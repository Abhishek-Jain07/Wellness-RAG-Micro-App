
import faiss
import numpy as np
import pickle
import os
from sentence_transformers import SentenceTransformer
from app.core.config import get_settings
from app.services.logging import db
import logging

settings = get_settings()

class VectorStore:
    def __init__(self):
        self.encoder = SentenceTransformer('all-MiniLM-L6-v2')
        self.index = None
        self.dimension = 384
        self.index_path = "faiss_index.bin"
        self.chunks_path = "chunks.pkl"
        self.chunks_cache = {}
        self._load_index()

    def _load_index(self):
        if os.path.exists(self.index_path):
            self.index = faiss.read_index(self.index_path)
            logging.info("Loaded FAISS index from disk.")
        else:
            self.index = faiss.IndexFlatL2(self.dimension)
            logging.info("Created new FAISS index.")
            
        if os.path.exists(self.chunks_path):
            with open(self.chunks_path, "rb") as f:
                self.chunks_cache = pickle.load(f)

    def save_index(self):
        faiss.write_index(self.index, self.index_path)
        with open(self.chunks_path, "wb") as f:
            pickle.dump(self.chunks_cache, f)
        logging.info("Saved FAISS index and chunks to disk.")

    def chunk_text(self, text: str) -> list[str]:
        chunks = []
        paragraphs = text.split('\n\n')
        buffer = ''
        for p in paragraphs:
            if len(buffer) + len(p) <= settings.CHUNK_SIZE:
                buffer += '\n\n' + p if buffer else p
            else:
                if buffer:
                    chunks.append(buffer.strip())
                buffer = p
        if buffer:
            chunks.append(buffer.strip())
        return chunks

    async def ingest_text(self, text: str, source: str = "knowledge_base", title: str = "Unknown Source"):
        chunks = self.chunk_text(text)
        if not chunks:
            return 0
        
        embeddings = self.encoder.encode(chunks)
        start_id = self.index.ntotal
        self.index.add(np.array(embeddings, dtype='float32'))
        
        chunk_docs = []
        for i, chunk in enumerate(chunks):
            idx = start_id + i
            # Store title in metadata
            meta = {"text": chunk, "source": source, "title": title}
            self.chunks_cache[idx] = meta
            
            chunk_docs.append({
                "_id": idx,
                **meta
            })
        
        self.save_index()
        
        if db.db is not None:
             try:
                await db.db["chunks"].insert_many(chunk_docs)
             except Exception as e:
                logging.warning(f"MongoDB insert failed: {e}")
        
        return len(chunks)

    async def search(self, query: str, k: int = 3):
        if self.index.ntotal == 0:
            return []
            
        vector = self.encoder.encode([query])
        distances, indices = self.index.search(np.array(vector, dtype='float32'), k)
        
        results = []
        for idx in indices[0]:
            if idx != -1:
                idx = int(idx)
                # Fallback prefer memory for speed/simplicity here, or consistency
                meta = self.chunks_cache.get(idx)
                
                # If cache miss, try DB (though we load cache on start)
                if not meta and db.db is not None:
                    try:
                        doc = await db.db["chunks"].find_one({"_id": idx})
                        if doc:
                            meta = {"text": doc["text"], "source": doc["source"], "title": doc.get("title", "Unknown")}
                    except:
                        pass
                
                if meta:
                    results.append(meta) # Return full metadata object, not just text
        return results

vector_store = VectorStore()
