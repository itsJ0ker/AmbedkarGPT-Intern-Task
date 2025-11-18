"""
AmbedkarGPT - A RAG-based Q&A System
Built for understanding Dr. B.R. Ambedkar's speech on caste and social reform

This system uses LangChain to create a simple but effective question-answering
pipeline that retrieves relevant context from the speech and generates answers.
"""

import os
import sys
import warnings

# Suppress harmless warnings for cleaner output
warnings.filterwarnings('ignore', category=UserWarning)
warnings.filterwarnings('ignore', category=FutureWarning)

from langchain.text_splitter import CharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.llms import Ollama
from langchain.chains import RetrievalQA
from langchain.docstore.document import Document


def load_text_file(file_path):
    """
    Simple text file loader to avoid Windows compatibility issues.
    Returns a list of Document objects.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            text = f.read()
        return [Document(page_content=text, metadata={"source": file_path})]
    except Exception as e:
        raise Exception(f"Error loading file: {e}")


def initialize_system():
    """
    Sets up the RAG pipeline components.
    Returns the Q&A chain ready for queries.
    """
    print("Initializing AmbedkarGPT...")
    
    # Step 1: Load the speech text
    print("\nLoading speech.txt...")
    try:
        documents = load_text_file("speech.txt")
        print(f"Loaded {len(documents)} document(s)")
    except FileNotFoundError:
        print("Error: speech.txt not found. Make sure it's in the same directory.")
        sys.exit(1)
    except Exception as e:
        print(f"Error loading file: {e}")
        sys.exit(1)
    
    # Step 2: Split text into chunks
    # Using smaller chunks for better precision with this short text
    print("\nSplitting text into chunks...")
    text_splitter = CharacterTextSplitter(
        chunk_size=200,
        chunk_overlap=50,
        separator=". "
    )
    chunks = text_splitter.split_documents(documents)
    print(f"Created {len(chunks)} text chunks")
    
    # Step 3: Create embeddings
    # Using HuggingFace's sentence-transformers - runs locally, no API needed
    print("\nLoading embedding model...")
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    print("Embedding model ready")
    
    # Step 4: Build vector store with ChromaDB
    print("\nCreating vector database...")
    
    # Suppress ChromaDB telemetry errors (harmless warnings)
    import io
    
    # Temporarily redirect stderr to suppress telemetry errors
    stderr_backup = sys.stderr
    sys.stderr = io.StringIO()
    
    try:
        vectorstore = Chroma.from_documents(
            documents=chunks,
            embedding=embeddings,
            persist_directory="./chroma_db"
        )
    finally:
        sys.stderr = stderr_backup
    
    print("Vector database created and persisted")
    
    # Step 5: Initialize Ollama LLM
    print("\nConnecting to Ollama (Mistral 7B)...")
    try:
        llm = Ollama(model="mistral", temperature=0.3)
        # Quick test to ensure Ollama is running
        llm.invoke("test")
        print("Ollama connection successful")
    except Exception as e:
        print(f"Error connecting to Ollama: {e}")
        print("Make sure Ollama is installed and running with: ollama pull mistral")
        sys.exit(1)
    
    # Step 6: Create the RetrievalQA chain
    print("\nBuilding Q&A chain...")
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=vectorstore.as_retriever(search_kwargs={"k": 3}),
        return_source_documents=True
    )
    print("Q&A chain ready")
    
    return qa_chain


def run_interactive_mode(qa_chain):
    """
    Runs an interactive Q&A session where users can ask questions.
    """
    print("\n" + "="*60)
    print("AmbedkarGPT is ready! Ask questions about the speech.")
    print("Type 'quit' or 'exit' to end the session.")
    print("="*60 + "\n")
    
    while True:
        question = input("Ask Anything: ").strip()
        
        if question.lower() in ['quit', 'exit', 'q']:
            print("\nThanks for using AmbedkarGPT. Goodbye!")
            break
        
        if not question:
            print("Please enter a valid question.\n")
            continue
        
        print("\nThinking...\n")
        
        try:
            # Suppress ChromaDB telemetry errors during query
            import io
            import contextlib
            
            stderr_backup = sys.stderr
            sys.stderr = io.StringIO()
            
            try:
                result = qa_chain.invoke({"query": question})
            finally:
                sys.stderr = stderr_backup
            
            answer = result['result']
            
            print(f"Answer:\n{answer}\n")
            
            # Optionally show source chunks (helpful for debugging)
            if result.get('source_documents'):
                print(f"(Based on {len(result['source_documents'])} relevant text chunks)")
            
            print("-" * 60 + "\n")
            
        except Exception as e:
            print(f"Error processing question: {e}\n")


def main():
    """
    Main entry point for the application.
    """
    try:
        qa_chain = initialize_system()
        run_interactive_mode(qa_chain)
    except KeyboardInterrupt:
        print("\n\nSession interrupted. Goodbye!")
        sys.exit(0)
    except Exception as e:
        print(f"\nUnexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
