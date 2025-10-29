# Quick Start Guide

Get up and running with Agent Usecase 2 in 5 minutes!

## Prerequisites

- Python 3.9+
- OpenAI API Key ([Get one here](https://platform.openai.com/api-keys))

## Installation

### 1. Set Up Environment

```bash
# Create virtual environment
python -m venv venv

# Activate it
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure

Create `.env` file:

```bash
echo 'OPENAI_API_KEY=your_key_here
LOG_LEVEL=INFO
LOG_FORMAT=colored
ENVIRONMENT=development' > .env
```

Replace `your_key_here` with your actual OpenAI API key.

### 3. Run

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 4. Test

Visit: http://localhost:8000/docs

Try the example request:

```bash
curl -X POST http://localhost:8000/agent \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Show me account details for A-011977763",
    "user_id": "USER-001",
    "title": "Account Query",
    "account_id": "A-011977763"
  }'
```

## What's Next?

- [Full Setup Guide](docs/SETUP.md)
- [API Reference](docs/API_REFERENCE.md)
- [Agent Workflow](docs/AGENT_WORKFLOW.md)
- [Environment Setup](docs/ENV_SETUP.md)

## Troubleshooting

**Issue**: ModuleNotFoundError
**Fix**: `pip install -r requirements.txt`

**Issue**: Invalid API key
**Fix**: Check your `.env` file has a valid OpenAI API key

**Issue**: Port in use
**Fix**: Change port: `--port 8001`

For more help, see [docs/SETUP.md](docs/SETUP.md)


