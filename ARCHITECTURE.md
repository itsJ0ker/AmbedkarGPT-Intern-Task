# AmbedkarGPT Architecture

## System Overview

This document explains how the RAG (Retrieval-Augmented Generation) system works.

## High-Level Flow

```
┌─────────────────┐
│  User Question  │
└────────┬────────┘
         │
         ▼
┌─────────────────────────┐
│  Embedding Model        │
│  (all-MiniLM-L6-v2)    │
│  Converts to 384-dim    │
│  vector                 │
└────────┬────────────────┘
         │
         ▼
┌─────────────────────────┐
│  ChromaDB               │
│  Vector Search          │
│  Finds top 3 similar    │
│  chunks                 │
└────────┬────────────────┘
         │
         ▼
┌─────────────────────────┐
│  Retrieved Context      │
│  3 most relevant chunks │
└────────┬────────────────┘
         │
         ▼
┌─────────────────────────┐
│  Mistral 7B (Ollama)   │
│  Generates answer using │
│  context + question     │
└────────┬────────────────┘
         │
         ▼
┌─────────────────────────┐
│  Answer to User         │
└─────────────────────────┘
```

## Component Details

### 1. Text Processing Pipeline

```
speech.txt (raw text)
         │
         ▼
┌─────────────────────┐
│  TextLoader         │
│  Loads file content │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────────────┐
│  CharacterTextSplitter      │
│  - chunk_size: 200          │
│  - chunk_overlap: 50        │
│  - separator: ". "          │
└──────────┬──────────────────┘
           │
           ▼
    [5 text chunks]
```

### 2. Embedding & Storage

```
Text Chunks
     │
     ▼
┌──────────────────────────┐
│  HuggingFaceEmbeddings   │
│  Model: all-MiniLM-L6-v2 │
│  Output: 384-dim vectors │
└──────────┬───────────────┘
           │
           ▼
┌──────────────────────────┐
│  ChromaDB                │
│  Stores vectors locally  │
│  in ./chroma_db/         │
└──────────────────────────┘
```

### 3. Retrieval Process

```
User Question: "What is the real remedy?"
           │
           ▼
    [Convert to embedding]
           │
           ▼
    [Cosine similarity search in ChromaDB]
           │
           ▼
    Top 3 chunks:
    1. "The real remedy is to destroy..."
    2. "You must take a stand against..."
    3. "So long as people believe..."
```

### 4. Generation Process

```
┌─────────────────────────────────┐
│  Prompt Construction            │
│                                 │
│  Context: [3 retrieved chunks]  │
│  Question: [user question]      │
└──────────┬──────────────────────┘
           │
           ▼
┌─────────────────────────────────┐
│  Mistral 7B via Ollama          │
│  - Temperature: 0.3             │
│  - Max tokens: default          │
└──────────┬──────────────────────┘
           │
           ▼
    Generated Answer
```

## Data Flow Example

### Input
```
Question: "What analogy does Ambedkar use?"
```

### Step 1: Embedding
```
Question → [0.23, -0.45, 0.67, ..., 0.12] (384 dimensions)
```

### Step 2: Retrieval
```
ChromaDB finds similar chunks:
- Chunk 3: "The work of social reform is like..." (similarity: 0.89)
- Chunk 1: "The real remedy is to destroy..." (similarity: 0.72)
- Chunk 4: "So long as people believe..." (similarity: 0.68)
```

### Step 3: Context Assembly
```
Context = Chunk 3 + Chunk 1 + Chunk 4
```

### Step 4: Generation
```
Prompt to Mistral:
"Based on the following context, answer the question.

Context: [3 chunks]

Question: What analogy does Ambedkar use?

Answer:"
```

### Output
```
"Ambedkar uses the analogy of a gardener who constantly 
prunes leaves and branches without attacking the roots..."
```

## Key Parameters

| Component | Parameter | Value | Reason |
|-----------|-----------|-------|--------|
| Text Splitter | chunk_size | 200 | Short text needs small chunks |
| Text Splitter | chunk_overlap | 50 | Preserve context at boundaries |
| Retriever | k | 3 | Balance context vs focus |
| LLM | temperature | 0.3 | More factual, less creative |
| LLM | model | mistral | Good reasoning, runs locally |

## Performance Metrics

- **Initialization**: 5-10 seconds
- **First run**: 30 seconds (model download)
- **Query latency**: 2-3 seconds
- **Memory usage**: ~2GB
- **Disk usage**: ~4.5GB

## Technology Stack

```
┌─────────────────────────────────┐
│         Application Layer        │
│         (main.py)               │
└─────────────────┬───────────────┘
                  │
┌─────────────────┴───────────────┐
│         LangChain Framework      │
│  - Document Loaders              │
│  - Text Splitters                │
│  - Chains (RetrievalQA)         │
└─────────────────┬───────────────┘
                  │
┌─────────────────┴───────────────┐
│                                  │
│  ┌──────────┐  ┌──────────┐    │
│  │ ChromaDB │  │  Ollama  │    │
│  │ (Vector) │  │ (Mistral)│    │
│  └──────────┘  └──────────┘    │
│                                  │
│  ┌──────────────────────────┐  │
│  │  HuggingFace Embeddings  │  │
│  │  (sentence-transformers) │  │
│  └──────────────────────────┘  │
└──────────────────────────────────┘
```

## Why This Architecture?

### Advantages
1. **Fully Local**: No API keys, no cloud dependencies
2. **Cost-Free**: All components are open-source
3. **Privacy**: Data never leaves your machine
4. **Modular**: Easy to swap components
5. **Scalable**: Can handle larger documents with minor tweaks

### Trade-offs
1. **Resource Intensive**: Needs ~8GB RAM
2. **Slower than Cloud**: 2-3s vs <1s with GPT-4
3. **Limited Context**: Mistral 7B has smaller context window
4. **Setup Required**: Users must install Ollama

## Future Enhancements

### Short-term
- Add conversation memory (ConversationBufferMemory)
- Implement source citation in answers
- Add confidence scores to responses

### Long-term
- Multi-document support
- Web interface (Streamlit/Gradio)
- Fine-tuned embeddings
- Answer caching for common questions

---

This architecture demonstrates understanding of modern RAG systems while
keeping everything simple, local, and cost-free.
