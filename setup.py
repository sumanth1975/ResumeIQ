#!/usr/bin/env python3
"""
ResumeIQ Setup Script
Complete installation and configuration for ResumeIQ
"""

import subprocess
import sys
import os
from pathlib import Path

def check_python_version():
    """Check Python version compatibility"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        sys.exit(1)
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro} detected")

def create_directories():
    """Create project directory structure"""
    directories = [
        "assets",
        "config",
        "core",
        "ui",
        "data",
        "sample",
        "tests",
        "logs"
    ]
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"📁 Created directory: {directory}")

def install_dependencies():
    """Install required packages"""
    print("\n📦 Installing dependencies...")
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ])
        print("✅ Dependencies installed successfully")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing dependencies: {e}")
        sys.exit(1)

def download_nltk_data():
    """Download required NLTK data"""
    try:
        import nltk
        nltk.download('punkt', quiet=True)
        nltk.download('averaged_perceptron_tagger', quiet=True)
        nltk.download('maxent_ne_chunker', quiet=True)
        nltk.download('words', quiet=True)
        print("✅ NLTK data downloaded")
    except Exception as e:
        print(f"⚠️  NLTK download warning: {e}")

def verify_installation():
    """Verify key dependencies are installed"""
    required_modules = [
        'streamlit',
        'fitz',  # PyMuPDF
        'docx',
        'sentence_transformers',
        'yake',
        'sklearn',
        'numpy',
        'pandas'
    ]
    
    print("\n🔍 Verifying installation...")
    for module in required_modules:
        try:
            __import__(module)
            print(f"✅ {module}")
        except ImportError:
            print(f"❌ {module} - Not installed")
            return False
    return True

def main():
    """Main setup process"""
    print("""
    ╔══════════════════════════════════════╗
    ║        ResumeIQ Setup Wizard         ║
    ║    AI-Powered Resume Analyzer        ║
    ╚══════════════════════════════════════╝
    """)
    
    check_python_version()
    create_directories()
    install_dependencies()
    download_nltk_data()
    
    if verify_installation():
        print("\n" + "="*40)
        print("🎉 ResumeIQ setup completed successfully!")
        print("="*40)
        print("\n🚀 To launch ResumeIQ:")
        print("   streamlit run app.py")
        print("\n📚 For more information:")
        print("   See README.md")
    else:
        print("\n❌ Installation verification failed")
        print("   Please check the errors above")
        sys.exit(1)

if __name__ == "__main__":
    main()