"""Verify project setup and configuration."""
import sys
from pathlib import Path


def check_directory_structure():
    """Check if all required directories exist."""
    required_dirs = [
        "app",
        "agents",
        "tools",
        "memory",
        "logs",
        "config",
        "tests",
        "mock_data",
        "prompts",
        "docs",
        "conversation_history",
    ]
    
    missing_dirs = []
    for dir_name in required_dirs:
        if not Path(dir_name).exists():
            missing_dirs.append(dir_name)
    
    if missing_dirs:
        print("❌ Missing directories:", ", ".join(missing_dirs))
        return False
    
    print("✅ All required directories exist")
    return True


def check_files():
    """Check if critical files exist."""
    required_files = [
        "requirements.txt",
        "README.md",
        "app/main.py",
        "agents/supervisor_agent.py",
        "tools/fetch_account_details.py",
        "memory/conversation_memory.py",
        "config/config.py",
        "logs/logger.py",
    ]
    
    missing_files = []
    for file_name in required_files:
        if not Path(file_name).exists():
            missing_files.append(file_name)
    
    if missing_files:
        print("❌ Missing files:", ", ".join(missing_files))
        return False
    
    print("✅ All required files exist")
    return True


def check_env_file():
    """Check if .env file exists and has required variables."""
    env_file = Path(".env")
    
    if not env_file.exists():
        print("⚠️  .env file not found - you need to create it")
        print("   See docs/ENV_SETUP.md for instructions")
        return False
    
    print("✅ .env file exists")
    
    # Try to read and validate
    try:
        with open(env_file, "r") as f:
            content = f.read()
            if "OPENAI_API_KEY" not in content:
                print("⚠️  OPENAI_API_KEY not found in .env")
                return False
            if "OPENAI_API_KEY=your_openai_api_key" in content:
                print("⚠️  Please replace placeholder API key with your actual key")
                return False
            print("✅ .env configuration looks valid")
            return True
    except Exception as e:
        print(f"❌ Error reading .env: {e}")
        return False


def check_mock_data():
    """Check if mock data files exist."""
    mock_files = [
        "mock_data/accounts.json",
        "mock_data/facilities.json",
    ]
    
    missing_files = []
    for file_name in mock_files:
        if not Path(file_name).exists():
            missing_files.append(file_name)
    
    if missing_files:
        print("❌ Missing mock data files:", ", ".join(missing_files))
        return False
    
    print("✅ Mock data files exist")
    return True


def check_dependencies():
    """Check if dependencies are installed."""
    try:
        import fastapi
        import langchain
        import langchain_openai
        import loguru
        import pydantic
        print("✅ All key dependencies are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing dependencies: {e}")
        print("   Run: pip install -r requirements.txt")
        return False


def main():
    """Run all verification checks."""
    print("=" * 50)
    print("Agent Usecase 2 - Setup Verification")
    print("=" * 50)
    print()
    
    checks = [
        ("Directory Structure", check_directory_structure),
        ("Required Files", check_files),
        ("Mock Data", check_mock_data),
        ("Dependencies", check_dependencies),
        ("Environment File", check_env_file),
    ]
    
    results = []
    for check_name, check_func in checks:
        print(f"\n{check_name}:")
        print("-" * 40)
        results.append(check_func())
    
    print("\n" + "=" * 50)
    print("Summary:")
    print("=" * 50)
    
    if all(results):
        print("✅ All checks passed! Project is ready to run.")
        print("\nNext steps:")
        print("  1. Make sure .env has your OpenAI API key")
        print("  2. Run: uvicorn app.main:app --reload")
        print("  3. Visit: http://localhost:8000/docs")
    else:
        print("⚠️  Some checks failed. Please review the messages above.")
        print("\nFor help, see:")
        print("  - docs/SETUP.md")
        print("  - docs/ENV_SETUP.md")
    
    return all(results)


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)


