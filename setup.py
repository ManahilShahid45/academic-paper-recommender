#!/usr/bin/env python3
import subprocess
import sys

def install_packages():
    packages = [
        "flask==2.3.3",
        "pandas==2.0.3", 
        "numpy==1.24.3",
        "scikit-learn==1.3.0",
        "gensim==4.3.1",
        "spacy==3.6.1",
        "networkx==3.1",
        "plotly==5.15.0",
        "nltk==3.8.1",
        "python-dotenv==1.0.0"
    ]
    
    print("🚀 Installing all required packages...")
    
    # Install packages
    for package in packages:
        print(f"📦 Installing {package}...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
    
    # Download spaCy model
    print("🔧 Downloading spaCy English model...")
    subprocess.check_call([sys.executable, "-m", "spacy", "download", "en_core_web_sm"])
    
    # Download NLTK data
    print("📚 Downloading NLTK data...")
    import nltk
    nltk.download('punkt')
    nltk.download('stopwords')
    
    print("✅ All dependencies installed successfully!")
    print("🎯 Now run: python app.py")

if __name__ == "__main__":
    install_packages()