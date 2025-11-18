# Quick Start Guide (Windows)

Follow these steps to get AmbedkarGPT running on your Windows machine.

## Step-by-Step Setup

### 1. Install Ollama (if not already installed)

1. Go to [https://ollama.ai](https://ollama.ai)
2. Download the Windows installer
3. Run the installer
4. Open Command Prompt and verify:
   ```cmd
   ollama --version
   ```

### 2. Download Mistral Model

In Command Prompt:
```cmd
ollama pull mistral
```

This will download the Mistral 7B model (~4GB). Wait for it to complete.

### 3. Set Up Python Environment

Open Command Prompt in the project folder:

```cmd
REM Create virtual environment
python -m venv venv

REM Activate it
venv\Scripts\activate

REM Install dependencies
pip install -r requirements.txt
```

### 4. Verify Setup (Optional but Recommended)

```cmd
python test_setup.py
```

This will check if everything is configured correctly.

### 5. Run the Application

```cmd
python main.py
```

## Sample Questions to Try

Once the system is running, try these questions:

1. "What is the real remedy according to Ambedkar?"
2. "What does he say about the shastras?"
3. "What analogy does he use for social reform?"
4. "What is the real enemy?"
5. "Can you have both caste practice and belief in shastras?"

## Troubleshooting

**"python is not recognized"**
- Install Python from [python.org](https://python.org)
- Make sure to check "Add Python to PATH" during installation

**"ollama is not recognized"**
- Restart Command Prompt after installing Ollama
- Check if Ollama is in your PATH

**Slow performance**
- First run downloads the embedding model (~80MB)
- Mistral 7B needs decent RAM (8GB+ recommended)
- Subsequent runs are faster

**"Error connecting to Ollama"**
- Make sure Ollama is running (it should auto-start)
- Try: `ollama run mistral "test"` to verify

## Need Help?

Check the main README.md for detailed documentation and troubleshooting.
