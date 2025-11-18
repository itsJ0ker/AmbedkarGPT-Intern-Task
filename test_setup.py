"""
Quick setup verification script
Run this before main.py to check if everything is configured correctly
"""

import sys

def check_python_version():
    """Check if Python version is 3.8+"""
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"Python {version.major}.{version.minor}.{version.micro} - OK")
        return True
    else:
        print(f"Python {version.major}.{version.minor} - Need 3.8+")
        return False

def check_imports():
    """Check if all required packages are installed"""
    packages = {
        'langchain': 'LangChain',
        'chromadb': 'ChromaDB',
        'sentence_transformers': 'Sentence Transformers',
        'ollama': 'Ollama'
    }
    
    all_good = True
    for module, name in packages.items():
        try:
            __import__(module)
            print(f"{name} - Installed")
        except ImportError:
            print(f"{name} - Missing")
            all_good = False
    
    return all_good

def check_ollama():
    """Check if Ollama is accessible"""
    try:
        from ollama import Client
        client = Client()
        models = client.list()
        
        # Check if mistral is available
        model_names = [m['name'] for m in models.get('models', [])]
        if any('mistral' in name.lower() for name in model_names):
            print("Ollama with Mistral - Ready")
            return True
        else:
            print("Mistral model not found. Run: ollama pull mistral")
            return False
    except Exception as e:
        print(f"Ollama - Not accessible ({str(e)[:50]}...)")
        print("  Make sure Ollama is installed and running")
        return False

def check_files():
    """Check if required files exist"""
    import os
    
    if os.path.exists('speech.txt'):
        print("speech.txt - Found")
        return True
    else:
        print("speech.txt - Missing")
        return False

def main():
    print("="*60)
    print("AmbedkarGPT - Setup Verification")
    print("="*60 + "\n")
    
    checks = [
        ("Python Version", check_python_version),
        ("Required Packages", check_imports),
        ("Speech File", check_files),
        ("Ollama Setup", check_ollama)
    ]
    
    results = []
    for name, check_func in checks:
        print(f"\nChecking {name}...")
        results.append(check_func())
    
    print("\n" + "="*60)
    if all(results):
        print("All checks passed! You're ready to run main.py")
    else:
        print("Some checks failed. Please fix the issues above.")
    print("="*60)

if __name__ == "__main__":
    main()
