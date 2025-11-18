# Quick Reference Card

Essential commands and information for AmbedkarGPT.

## Setup Commands

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install Ollama model
ollama pull mistral
```

## Run Commands

```bash
# Verify setup
python test_setup.py

# Run application
python main.py

# Or use batch file (Windows)
run.bat
```

## Project Files

| File | Purpose |
|------|---------|
| `main.py` | Core application code |
| `speech.txt` | Dr. Ambedkar's speech |
| `requirements.txt` | Python dependencies |
| `test_setup.py` | Setup verification |
| `run.bat` | Windows launcher |

## Documentation Files

| File | Content |
|------|---------|
| `README.md` | Main documentation |
| `QUICKSTART.md` | Windows setup guide |
| `ARCHITECTURE.md` | System design |
| `TROUBLESHOOTING.md` | Common issues |
| `SETUP_NOTES.md` | Development notes |
| `SUBMISSION_CHECKLIST.md` | Submission guide |

## Key Parameters

```python
# Text Splitting
chunk_size = 200
chunk_overlap = 50

# Retrieval
k = 3  # Top 3 chunks

# LLM
temperature = 0.3
model = "mistral"
```

## Sample Questions

1. What is the real remedy according to Ambedkar?
2. What does he say about the shastras?
3. What analogy does he use for social reform?
4. What is the real enemy?
5. Can you have both caste practice and belief in shastras?

## Common Issues

| Problem | Solution |
|---------|----------|
| Ollama not found | `ollama pull mistral` |
| Import errors | Activate venv, reinstall deps |
| Slow first run | Model downloading (normal) |
| speech.txt not found | Run from project directory |

## Tech Stack

- **Framework**: LangChain 0.1.0
- **Vector DB**: ChromaDB 0.4.22
- **Embeddings**: sentence-transformers 2.3.1
- **LLM**: Ollama 0.1.6 (Mistral 7B)
- **Language**: Python 3.8+

## System Requirements

- Python 3.8+
- 8GB RAM (minimum)
- 5GB disk space
- Windows/Mac/Linux

## Useful Links

- Ollama: https://ollama.ai
- LangChain: https://python.langchain.com
- ChromaDB: https://docs.trychroma.com
- HuggingFace: https://huggingface.co

## Git Commands

```bash
# Initialize repo
git init
git add .
git commit -m "Initial commit: AmbedkarGPT RAG system"

# Push to GitHub
git remote add origin https://github.com/USERNAME/AmbedkarGPT-Intern-Task.git
git branch -M main
git push -u origin main
```

## Exit Commands

Type any of these to quit:
- `quit`
- `exit`
- `q`
- `Ctrl+C`

---

Keep this handy for quick reference!
