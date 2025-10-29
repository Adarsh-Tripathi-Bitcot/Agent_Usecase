# Agent Usecase 2 - AI-Powered Single-Agent Architecture

A sophisticated FastAPI-based AI agent system built with LangGraph for intelligent user interactions, account management, facility management, and note management with conversation memory.

## Features

- 🤖 **AI-Powered Agent**: Built with LangGraph's `create_react_agent` and OpenAI GPT models
- 🔄 **ReAct Pattern**: Intelligent reasoning and acting for tool usage
- 💾 **Dual Memory System**: LangGraph MemorySaver + file-based conversation history
- 📊 **Account Management**: Retrieve detailed account information
- 🏢 **Facility Management**: Fetch facility details
- 📝 **Note Management**: Save and retrieve user notes
- 💬 **Multi-Turn Conversations**: Maintains context across interactions
- 🧠 **Conversation Memory**: Short-term memory with thread-based isolation
- 📋 **Structured Logging**: Comprehensive logging with Loguru
- 🚀 **FastAPI REST API**: Modern async API with automatic documentation
- ✅ **Comprehensive Testing**: 100% code coverage with pytest

## Quick Start

### 1. Prerequisites

- Python 3.9 or higher
- OpenAI API key

### 2. Installation

```bash
# Clone or navigate to the project
cd "Agent_Usecase_2"

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configuration

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key_here
LOG_LEVEL=INFO
LOG_FORMAT=colored
ENVIRONMENT=development
```

### 4. Run the Application

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Visit `http://localhost:8000` to access the API.

## API Documentation

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Usage Example

```python
import requests

response = requests.post(
    "http://localhost:8000/agent",
    json={
        "text": "Show me account details for A-011977763",
        "user_id": "USER-001",
        "title": "Account Query",
        "account_id": "A-011977763"
    }
)

print(response.json())
```

## Project Structure

```
Agent_Usecase_2/
├── app/                    # FastAPI application
├── agents/                 # Agent implementation
├── tools/                  # LangGraph tools
├── memory/                 # Conversation memory
├── config/                 # Configuration
├── logs/                   # Logging
├── mock_data/             # Mock data
├── prompts/               # Prompt templates
├── tests/                 # Unit tests
├── docs/                  # Documentation
├── conversation_history/  # Stored conversations
└── requirements.txt       # Dependencies
```

## Testing

Run all tests:

```bash
pytest
```

With coverage:

```bash
pytest --cov=. --cov-report=html
```

## Features in Detail

### Agent Capabilities

- **Fetch Account Details**: Retrieve comprehensive account information
- **Fetch Facility Details**: Get detailed facility information
- **Save Notes**: Store user notes with timestamps
- **Fetch Notes**: Retrieve previous notes
- **Context Awareness**: Understands multi-turn conversations
- **Smart Categorization**: Automatically categorizes responses for UI

### Conversation Memory

- Maintains last 10 messages per user
- Filters by account_id
- Isolated storage per user
- Timestamp tracking

### Logging

- Structured logging with Loguru
- Colored output in development
- JSON logs in production
- Console and file logging
- Rotation and compression

## Documentation

See the `docs/` folder for detailed documentation:

- [Project Overview](docs/README.md)
- [Agent Workflow](docs/AGENT_WORKFLOW.md)
- [API Reference](docs/API_REFERENCE.md)
- [Testing Guide](docs/TESTING.md)

## Requirements

See `requirements.txt` for all dependencies. Key packages:

- fastapi
- uvicorn
- langchain
- langchain-openai
- langgraph
- pydantic
- loguru
- pytest
- pytest-cov

## Development

### Running in Development Mode

```bash
uvicorn app.main:app --reload
```

### Running Tests

```bash
pytest -v
```

### Checking Linting

```bash
# Add your preferred linter
```

## API Endpoints

- `GET /` - Root endpoint
- `GET /health` - Health check
- `POST /agent` - Main agent endpoint
- `GET /conversation/{user_id}` - Get conversation history
- `DELETE /conversation/{user_id}` - Clear conversation history

## License

This project is for demonstration and educational purposes.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## Support

For issues and questions, please open an issue in the repository.

