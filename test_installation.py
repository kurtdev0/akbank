"""
Test script to verify the Movie RAG Chatbot installation
"""
import sys
import importlib

def test_imports():
    """Test if all required packages can be imported"""
    required_packages = [
        'streamlit',
        'langchain',
        'langchain_openai',
        'langchain_community',
        'openai',
        'chromadb',
        'pandas',
        'numpy',
        'tiktoken',
        'dotenv'
    ]
    
    print("🧪 Testing package imports...")
    failed_imports = []
    
    for package in required_packages:
        try:
            importlib.import_module(package)
            print(f"✅ {package}")
        except ImportError as e:
            print(f"❌ {package}: {e}")
            failed_imports.append(package)
    
    if failed_imports:
        print(f"\n❌ Failed to import: {', '.join(failed_imports)}")
        print("Please install missing packages: pip install -r requirements.txt")
        return False
    else:
        print("\n✅ All packages imported successfully!")
        return True

def test_app_modules():
    """Test if app modules can be imported"""
    print("\n🧪 Testing app modules...")
    
    try:
        from app.config import OPENAI_MODEL, EMBEDDING_MODEL
        print("✅ app.config")
    except ImportError as e:
        print(f"❌ app.config: {e}")
        return False
    
    try:
        from app.data_loader import MovieDataLoader
        print("✅ app.data_loader")
    except ImportError as e:
        print(f"❌ app.data_loader: {e}")
        return False
    
    try:
        from app.vector_store import MovieVectorStore
        print("✅ app.vector_store")
    except ImportError as e:
        print(f"❌ app.vector_store: {e}")
        return False
    
    try:
        from app.rag_pipeline import MovieRAGPipeline
        print("✅ app.rag_pipeline")
    except ImportError as e:
        print(f"❌ app.rag_pipeline: {e}")
        return False
    
    try:
        from app.main import MovieRAGApp
        print("✅ app.main")
    except ImportError as e:
        print(f"❌ app.main: {e}")
        return False
    
    print("\n✅ All app modules imported successfully!")
    return True

def test_data_files():
    """Test if data files exist"""
    print("\n🧪 Testing data files...")
    
    import os
    
    data_file = "data/movies_dataset.json"
    if os.path.exists(data_file):
        print(f"✅ {data_file}")
    else:
        print(f"❌ {data_file} not found")
        return False
    
    env_template = "env_template.txt"
    if os.path.exists(env_template):
        print(f"✅ {env_template}")
    else:
        print(f"❌ {env_template} not found")
        return False
    
    print("\n✅ All data files found!")
    return True

def main():
    """Main test function"""
    print("🎬 Movie RAG Chatbot - Installation Test")
    print("=" * 50)
    
    all_tests_passed = True
    
    # Test package imports
    if not test_imports():
        all_tests_passed = False
    
    # Test app modules
    if not test_app_modules():
        all_tests_passed = False
    
    # Test data files
    if not test_data_files():
        all_tests_passed = False
    
    print("\n" + "=" * 50)
    if all_tests_passed:
        print("🎉 All tests passed! The installation is ready.")
        print("\nNext steps:")
        print("1. Copy env_template.txt to .env")
        print("2. Add your OpenAI API key to .env")
        print("3. Run: python run_app.py")
    else:
        print("❌ Some tests failed. Please fix the issues above.")
        sys.exit(1)

if __name__ == "__main__":
    main()
