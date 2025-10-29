# Setup Guide

## Step-by-Step Installation

### 1. Prerequisites

Ensure you have the following installed:
- Python 3.9 or higher
- pip (Python package manager)
- Git (optional)

Verify Python version:
```bash
python --version
```

### 2. Create Virtual Environment

```bash
# Navigate to project directory
cd "Agent_Usecase_2"

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```bash
# Copy and edit the example (Linux/Mac)
cp .env.example .env
# Or create manually

# Edit the .env file
nano .env  # or use your preferred editor
```

Add your OpenAI API key:

```env
OPENAI_API_KEY=sk-your-actual-api-key-here
LOG_LEVEL=INFO
LOG_FORMAT=colored
ENVIRONMENT=development
```

### 5. Verify Installation

```bash
# Check that all dependencies are installed
pip list

# Verify configuration
python -c "from config.config import settings; print('Configuration loaded successfully')"
```

### 6. Run the Application

#### Option 1: Using uvicorn directly
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### Option 2: Using the run script
```bash
python app/run.py
```

#### Option 3: Using the entry point (if installed)
```bash
agent-server
```

### 7. Verify It's Running

Open your browser and visit:
- API: http://localhost:8000
- Swagger UI: http://localhost:8000/docs
- Health Check: http://localhost:8000/health

### 8. Run Tests

```bash
# Install development dependencies (if not already installed)
pip install -r requirements.txt

# Run all tests
pytest

# Run tests with coverage
pytest --cov=. --cov-report=html

# View coverage report
# Open htmlcov/index.html in your browser
```

## Troubleshooting

### Issue: ModuleNotFoundError

**Problem**: Dependencies not installed

**Solution**:
```bash
pip install -r requirements.txt
```

### Issue: Import error for configuration

**Problem**: Missing `.env` file or invalid API key

**Solution**:
1. Create `.env` file in project root
2. Add required environment variables
3. Ensure OpenAI API key is valid

### Issue: Port already in use

**Problem**: Port 8000 is already in use

**Solution**:
```bash
# Change port in app/run.py or use command line
uvicorn app.main:app --reload --port 8001
```

### Issue: OpenAI API errors

**Problem**: Invalid API key or rate limits

**Solution**:
1. Verify API key in `.env` file
2. Check OpenAI account for available credits
3. Ensure API key has not expired

### Issue: Tests failing

**Problem**: Test data or configuration issues

**Solution**:
```bash
# Run tests with verbose output
pytest -v -s

# Check specific test
pytest tests/test_tools.py -v
```

## Development Setup

### Recommended IDE Setup

1. Install VS Code or PyCharm
2. Install Python extension
3. Configure linting (flake8, pylint, or black)
4. Set up debugging configuration

### VS Code Launch Configuration

Create `.vscode/launch.json`:
```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "Python: FastAPI",
            "type": "python",
            "request": "launch",
            "program": "${workspaceFolder}/app/main.py",
            "console": "integratedTerminal",
            "args": [],
            "jinja": true
        }
    ]
}
```

## Additional Configuration

### Custom Port

Edit `app/run.py`:
```python
uvicorn.run(
    "app.main:app",
    host="0.0.0.0",
    port=8080,  # Change port here
    reload=True
)
```

### Custom Log Level

Edit `.env`:
```env
LOG_LEVEL=DEBUG  # Options: DEBUG, INFO, WARNING, ERROR
```

### Production Environment

Edit `.env`:
```env
ENVIRONMENT=production
LOG_FORMAT=json
```

## Next Steps

1. Review [API Reference](API_REFERENCE.md)
2. Check [Agent Workflow](AGENT_WORKFLOW.md)
3. Read [Testing Guide](TESTING.md)
4. Start building with the API!

## Need Help?

Check the documentation:
- [README](README.md)
- [API Reference](API_REFERENCE.md)
- [Agent Workflow](AGENT_WORKFLOW.md)
- [Testing Guide](TESTING.md)


