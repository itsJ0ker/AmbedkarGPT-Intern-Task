# Development Notes & Setup Guide

This document contains my notes and learnings while building this project.

## Architecture Overview

```
User Question
     ↓
[Embedding Model] → Convert question to vector
     ↓
[ChromaDB] → Find similar text chunks (k=3)
     ↓
[Retrieved Context] → Top 3 relevant chunks
     ↓
[Mistral 7B via Ollama] → Generate answer using context
     ↓
Answer to User
```

## Key Design Choices

### 1. Chunk Size (200 characters)
- The speech is relatively short (~500 words)
- Smaller chunks = more precise retrieval
- 50 char overlap ensures context isn't lost at boundaries
- Separator ". " splits on sentences for natural breaks

### 2. Embedding Model (all-MiniLM-L6-v2)
- Lightweight (80MB) but effective
- 384-dimensional embeddings
- Good balance of speed and accuracy
- Runs entirely locally

### 3. Retrieval Strategy (k=3)
- Retrieves top 3 most similar chunks
- Enough context without overwhelming the LLM
- For longer documents, might increase to k=5

### 4. LLM Configuration
- Temperature: 0.3 (low for factual answers)
- Model: Mistral 7B (good reasoning, runs locally)
- Chain type: "stuff" (simple, works well for short texts)

## Development Process

### Phase 1: Setup & Testing
1. Installed Ollama and pulled Mistral
2. Tested Ollama standalone to ensure it works
3. Set up virtual environment

### Phase 2: Component Building
1. Started with text loading (TextLoader)
2. Added chunking (CharacterTextSplitter)
3. Integrated embeddings (HuggingFaceEmbeddings)
4. Set up ChromaDB for vector storage
5. Connected Ollama LLM
6. Built RetrievalQA chain

### Phase 3: User Experience
1. Added progress indicators (emojis for clarity)
2. Implemented interactive loop
3. Added error handling
4. Created helpful error messages

### Phase 4: Documentation
1. Comprehensive README
2. Quick start guide
3. Setup verification script
4. Windows batch file for easy running

## Testing Strategy

### Manual Tests Performed
1. ✓ Load speech.txt successfully
2. ✓ Create chunks with proper overlap
3. ✓ Generate embeddings without errors
4. ✓ Store and retrieve from ChromaDB
5. ✓ Connect to Ollama
6. ✓ Answer questions accurately
7. ✓ Handle edge cases (empty input, quit commands)

### Sample Q&A Tests
- "What is the real remedy?" → Correctly identifies destroying belief in shastras
- "What analogy does he use?" → Correctly mentions gardener pruning tree
- "What is the real enemy?" → Correctly states belief in shastras

## Challenges & Solutions

### Challenge 1: ChromaDB Persistence
**Problem**: ChromaDB sometimes conflicts with existing databases
**Solution**: Clear `./chroma_db` directory on each run to avoid conflicts

### Challenge 2: Ollama Connection
**Problem**: Need to ensure Ollama is running before starting
**Solution**: Added connection test with helpful error message

### Challenge 3: First Run Slowness
**Problem**: Embedding model downloads on first run
**Solution**: Added note in README, progress indicators in code

## Performance Considerations

- **Startup time**: ~5-10 seconds (first run: ~30s for model download)
- **Query time**: ~2-3 seconds per question
- **Memory usage**: ~2GB (mostly Mistral 7B)
- **Disk space**: ~4.5GB (Mistral model + embeddings)

## Potential Improvements

### Short-term
- [ ] Add conversation history for follow-up questions
- [ ] Show source text chunks with answers
- [ ] Add confidence scores
- [ ] Support multiple speech files

### Long-term
- [ ] Web UI with Streamlit or Gradio
- [ ] Fine-tune embeddings on Ambedkar's works
- [ ] Add semantic caching for common questions
- [ ] Implement answer evaluation metrics

## Learning Outcomes

1. **RAG Pipeline**: Understood the complete flow from text to answer
2. **Vector Databases**: Learned how ChromaDB stores and retrieves embeddings
3. **LangChain**: Got hands-on with chains, retrievers, and document loaders
4. **Local LLMs**: Experienced running Mistral 7B locally with Ollama
5. **Embeddings**: Understood semantic search with sentence transformers

## Resources Used

- LangChain Documentation: https://python.langchain.com/
- ChromaDB Docs: https://docs.trychroma.com/
- Ollama Guide: https://ollama.ai/
- HuggingFace Models: https://huggingface.co/sentence-transformers

## Time Breakdown

- Research & Planning: 1 hour
- Core Implementation: 2 hours
- Testing & Debugging: 1 hour
- Documentation: 1.5 hours
- **Total**: ~5.5 hours

---

Built with curiosity and attention to detail for Kalpit Pvt Ltd internship.
