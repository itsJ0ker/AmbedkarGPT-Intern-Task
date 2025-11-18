# Troubleshooting Guide

Common issues and their solutions when running AmbedkarGPT.

## Installation Issues

### "python is not recognized"

**Problem**: Python not in system PATH

**Solution**:
1. Download Python from [python.org](https://python.org)
2. During installation, check "Add Python to PATH"
3. Restart Command Prompt
4. Verify: `python --version`

### "pip install fails with SSL error"

**Problem**: Network/firewall blocking downloads

**Solution**:
```bash
pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org -r requirements.txt
```

### "No module named 'langchain'"

**Problem**: Dependencies not installed or wrong environment

**Solution**:
```bash
# Make sure virtual environment is activated
venv\Scripts\activate

# Reinstall dependencies
pip install -r requirements.txt
```

## Ollama Issues

### "Error connecting to Ollama"

**Problem**: Ollama not installed or not running

**Solution**:
1. Install Ollama from [ollama.ai](https://ollama.ai)
2. Restart Command Prompt
3. Verify: `ollama --version`
4. Pull model: `ollama pull mistral`
5. Test: `ollama run mistral "hello"`

### "Model 'mistral' not found"

**Problem**: Mistral model not downloaded

**Solution**:
```bash
ollama pull mistral
```

Wait for the ~4GB download to complete.

### "Ollama connection timeout"

**Problem**: Ollama service not running

**Solution**:
- Windows: Ollama should auto-start. Check system tray.
- If not running: Search for "Ollama" in Start menu and launch it
- Verify: `ollama list` (should show mistral)

## Runtime Issues

### "speech.txt not found"

**Problem**: Running from wrong directory

**Solution**:
```bash
# Navigate to project directory
cd path\to\AmbedkarGPT-Intern-Task

# Verify file exists
dir speech.txt

# Run application
python main.py
```

### "ChromaDB error: database locked"

**Problem**: Previous instance still running or corrupted database

**Solution**:
```bash
# Stop any running instances (Ctrl+C)

# Delete database folder
rmdir /s /q chroma_db

# Run again
python main.py
```

### "Out of memory error"

**Problem**: Insufficient RAM for Mistral 7B

**Solution**:
- Close other applications
- Mistral 7B needs ~8GB RAM
- Consider using a smaller model: `ollama pull phi`
- Update main.py: `llm = Ollama(model="phi")`

## Performance Issues

### "First run is very slow"

**Problem**: Downloading embedding model (~80MB)

**Solution**:
- This is normal for first run
- Model is cached locally
- Subsequent runs are much faster
- Wait for download to complete

### "Each question takes 10+ seconds"

**Problem**: System resources or Ollama configuration

**Solution**:
1. Check CPU usage (Task Manager)
2. Ensure Ollama is using GPU if available
3. Close resource-heavy applications
4. Try smaller model: `ollama pull mistral:7b-instruct-q4_0`

### "Answers are incomplete or cut off"

**Problem**: LLM context window or generation limits

**Solution**:
Update main.py:
```python
llm = Ollama(
    model="mistral",
    temperature=0.3,
    num_predict=512  # Increase max tokens
)
```

## Quality Issues

### "Answers are not relevant"

**Problem**: Retrieval not finding right chunks

**Solution**:
1. Check chunk size in main.py
2. Increase k value (retrieve more chunks):
```python
retriever=vectorstore.as_retriever(search_kwargs={"k": 5})
```

### "Answers are too creative/hallucinating"

**Problem**: Temperature too high

**Solution**:
Lower temperature in main.py:
```python
llm = Ollama(model="mistral", temperature=0.1)
```

### "Answers are repetitive"

**Problem**: LLM configuration

**Solution**:
```python
llm = Ollama(
    model="mistral",
    temperature=0.3,
    repeat_penalty=1.2  # Penalize repetition
)
```

## Dependency Issues

### "ImportError: cannot import name 'TextLoader'"

**Problem**: LangChain version mismatch

**Solution**:
```bash
pip install --upgrade langchain==0.1.0
```

### "Sentence transformers download fails"

**Problem**: Network issue or disk space

**Solution**:
1. Check internet connection
2. Ensure ~500MB free disk space
3. Try manual download:
```bash
python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')"
```

## Windows-Specific Issues

### "Virtual environment activation fails"

**Problem**: Execution policy restriction

**Solution**:
```powershell
# Run PowerShell as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Then activate
venv\Scripts\activate
```

### "Path too long error"

**Problem**: Windows path length limit

**Solution**:
- Move project closer to root: `C:\Projects\AmbedkarGPT`
- Or enable long paths in Windows

## Testing Issues

### "test_setup.py fails on Ollama check"

**Problem**: Ollama API version mismatch

**Solution**:
- Update Ollama: Download latest from [ollama.ai](https://ollama.ai)
- Update Python client: `pip install --upgrade ollama`

### "GitHub Actions failing"

**Problem**: CI environment doesn't have Ollama

**Solution**:
- This is expected - CI only checks syntax
- Ollama tests are skipped in CI
- Full testing requires local setup

## Getting Help

If you're still stuck:

1. **Check logs**: Look for error messages in terminal
2. **Verify setup**: Run `python test_setup.py`
3. **Test components individually**:
   ```bash
   # Test Ollama
   ollama run mistral "test"
   
   # Test Python imports
   python -c "import langchain; import chromadb; print('OK')"
   ```

4. **Search issues**: Check GitHub issues for similar problems
5. **Ask for help**: Include error message and system info

## System Requirements

Minimum:
- Python 3.8+
- 8GB RAM
- 5GB free disk space
- Windows 10/11, macOS, or Linux

Recommended:
- Python 3.10+
- 16GB RAM
- 10GB free disk space
- SSD for faster performance

---

Most issues are related to Ollama setup or Python environment.
The test_setup.py script helps identify problems quickly.
