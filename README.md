# AmbedkarGPT - Intern Assignment

A command-line RAG (Retrieval-Augmented Generation) system that answers questions about Dr. B.R. Ambedkar's speech on caste and social reform.

## What This Does

This project demonstrates a complete RAG pipeline that:
1. Loads text from Dr. Ambedkar's speech
2. Breaks it into searchable chunks
3. Converts chunks into vector embeddings
4. Stores them in a local vector database
5. Retrieves relevant context for user questions
6. Generates accurate answers using an LLM

## Tech Stack

- **Framework**: LangChain (orchestrates the RAG pipeline)
- **Vector DB**: ChromaDB (local, no cloud needed)
- **Embeddings**: HuggingFace sentence-transformers/all-MiniLM-L6-v2
- **LLM**: Ollama with Mistral 7B (runs locally)
- **Language**: Python 3.8+

Everything runs locally - no API keys, no accounts, completely free.

## Prerequisites

Before running this project, you need:

1. **Python 3.8 or higher**
   ```bash
   python --version
   ```

2. **Ollama installed with Mistral model**
   
   Install Ollama:
   - **Linux/Mac**:
     ```bash
     curl -fsSL https://ollama.ai/install.sh | sh
     ```
   - **Windows**: Download from [ollama.ai](https://ollama.ai)
   
   Pull the Mistral model:
   ```bash
   ollama pull mistral
   ```
   
   Verify it's working:
   ```bash
   ollama run mistral "Hello"
   ```

## Installation & Setup

### Step 1: Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/AmbedkarGPT-Intern-Task.git
cd AmbedkarGPT-Intern-Task
```

### Step 2: Create a Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

This will install:
- LangChain for RAG orchestration
- ChromaDB for vector storage
- sentence-transformers for embeddings
- Ollama Python client

**Note**: First run will download the embedding model (~80MB). This is normal and only happens once.

## Running the Application

Make sure Ollama is running in the background, then:

```bash
python main.py
```

You'll see initialization steps, then you can start asking questions!

### Example Session

```
🚀 Initializing AmbedkarGPT...

📄 Loading speech.txt...
✓ Loaded 1 document(s)

✂️  Splitting text into chunks...
✓ Created 5 text chunks

🧠 Loading embedding model...
✓ Embedding model ready

💾 Creating vector database...
✓ Vector database created and persisted

🤖 Connecting to Ollama (Mistral 7B)...
✓ Ollama connection successful

🔗 Building QA chain...
✓ QA chain ready

============================================================
🎯 AmbedkarGPT is ready! Ask questions about the speech.
Type 'quit' or 'exit' to end the session.
============================================================

❓ Your question: What is the real remedy according to Ambedkar?

🔍 Searching and generating answer...

💡 Answer:
According to the text, the real remedy is to destroy the belief in the 
sanctity of the shastras. Ambedkar argues that as long as people believe 
the shastras are sacred and infallible, they will never be able to get 
rid of caste.

📚 (Based on 3 relevant text chunks)
------------------------------------------------------------

❓ Your question: What analogy does he use about social reform?

🔍 Searching and generating answer...

💡 Answer:
Ambedkar compares social reform to the work of a gardener who constantly 
prunes the leaves and branches of a tree without ever attacking the roots. 
This suggests that superficial reforms don't address the fundamental problem.

📚 (Based on 3 relevant text chunks)
------------------------------------------------------------

❓ Your question: quit

👋 Thanks for using AmbedkarGPT. Goodbye!
```

## Project Structure

```
AmbedkarGPT-Intern-Task/
│
├── main.py              # Main application code
├── speech.txt           # Dr. Ambedkar's speech text
├── requirements.txt     # Python dependencies
├── README.md           # This file
└── chroma_db/          # Vector database (created on first run)
```

## How It Works

### 1. Text Loading
The `TextLoader` reads `speech.txt` and creates a document object.

### 2. Text Chunking
`CharacterTextSplitter` breaks the text into smaller pieces (200 chars each with 50 char overlap). This helps with:
- More precise retrieval
- Better context matching
- Handling the LLM's context window

### 3. Embeddings
The HuggingFace model converts text chunks into 384-dimensional vectors that capture semantic meaning. Similar concepts end up close together in vector space.

### 4. Vector Storage
ChromaDB stores these embeddings locally in `./chroma_db`. When you ask a question, it finds the most similar chunks using cosine similarity.

### 5. Retrieval & Generation
The `RetrievalQA` chain:
- Converts your question to an embedding
- Finds the top 3 most relevant chunks
- Feeds them to Mistral 7B as context
- Generates a grounded answer

## Troubleshooting

### "Error connecting to Ollama"
- Make sure Ollama is installed and running
- Verify with: `ollama list` (should show mistral)
- Try: `ollama run mistral "test"`

### "speech.txt not found"
- Ensure you're running from the project directory
- Check that speech.txt exists in the same folder as main.py

### Slow first run
- The embedding model downloads on first use (~80MB)
- Subsequent runs are much faster

### Import errors
- Make sure your virtual environment is activated
- Try: `pip install -r requirements.txt --upgrade`

## Design Decisions

**Why these chunk sizes?**
The speech is short, so I used smaller chunks (200 chars) for precision. Larger texts would benefit from bigger chunks.

**Why k=3 for retrieval?**
Retrieves top 3 most relevant chunks. This balances context richness with staying focused on the question.

**Why temperature=0.3?**
Lower temperature makes the LLM more deterministic and factual, which is important for Q&A systems.

**Why "stuff" chain type?**
It's the simplest approach - stuffs all retrieved docs into the prompt. Perfect for short texts like this.

## Future Improvements

If I had more time, I'd add:
- Conversation memory for follow-up questions
- Source citation in answers
- Support for multiple documents
- Web interface with Streamlit
- Evaluation metrics (answer quality)

## Author

Built as part of the Kalpit Pvt Ltd AI Intern hiring process.

## License

This is an assignment project for educational purposes.
