# Agent Usecase 2 - Documentation

## Project Overview

Agent Usecase 2 is an AI-powered single-agent architecture built with FastAPI and LangGraph. This system enables intelligent interactions with users to retrieve account and facility details, manage notes, and support multi-turn conversations with structured outputs and short-term memory.

## Features

- **AI-Powered Agent**: Built with LangGraph's `create_react_agent` and OpenAI's GPT models
- **ReAct Pattern**: Intelligent reasoning and acting for optimal tool usage
- **Dual Memory**: LangGraph MemorySaver + file-based conversation history
- **Account Management**: Retrieve detailed account information
- **Facility Management**: Fetch facility details and information
- **Note Management**: Save and retrieve user notes
- **Conversation Memory**: Maintains context across multiple interactions with thread isolation
- **Structured Logging**: Comprehensive logging with Loguru
- **RESTful API**: FastAPI-based endpoints for integration
- **Multi-Turn Conversations**: Support for contextual follow-up questions

## Technology Stack

- **FastAPI**: Modern, fast web framework for building APIs
- **LangGraph**: Agent creation with `create_react_agent` and `MemorySaver`
- **LangChain**: LLM integration and tool management
- **OpenAI GPT**: Large language model for intelligent responses
- **ReAct Pattern**: Reasoning + Acting for intelligent tool usage
- **Pydantic**: Data validation and configuration management
- **Loguru**: Advanced logging with structured output
- **Pytest**: Testing framework with coverage support

## Project Structure

```
Agent_Usecase_2/
├── app/                    # FastAPI application
│   ├── __init__.py
│   └── main.py            # Main API server
├── agents/                # Agent implementation
│   ├── __init__.py
│   └── supervisor_agent.py # Supervisor agent
├── tools/                 # LangGraph tools
│   ├── __init__.py
│   ├── fetch_account_details.py
│   ├── fetch_facility_details.py
│   ├── save_notes.py
│   └── fetch_notes.py
├── memory/               # Conversation memory
│   ├── __init__.py
│   └── conversation_memory.py
├── config/               # Configuration management
│   └── config.py
├── logs/                 # Logging configuration
│   ├── __init__.py
│   └── logger.py
├── mock_data/           # Mock data files
│   ├── accounts.json
│   ├── facilities.json
│   ├── notes.json
│   └── conversations.json
├── prompts/             # Prompt templates
│   ├── __init__.py
│   └── agent_prompt.py
├── tests/               # Unit tests
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_tools.py
│   ├── test_memory.py
│   ├── test_api.py
│   └── test_config.py
├── docs/                # Documentation
│   ├── README.md
│   ├── AGENT_WORKFLOW.md
│   ├── API_REFERENCE.md
│   └── TESTING.md
├── conversation_history/ # Conversation storage
├── .env                 # Environment variables
├── requirements.txt     # Python dependencies
└── pytest.ini          # Pytest configuration
```

## Getting Started

### Prerequisites

- Python 3.9 or higher
- OpenAI API key

### Installation

1. **Clone or navigate to the project directory**

```bash
cd "Agent_Usecase_2"
```

2. **Create a virtual environment**

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

4. **Create a `.env` file in the root directory**

```env
OPENAI_API_KEY=your_openai_api_key_here
LOG_LEVEL=INFO
LOG_FORMAT=colored
ENVIRONMENT=development
```

5. **Run the application**

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

## API Documentation

Access the interactive API documentation at:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Usage Examples

See `docs/API_REFERENCE.md` for detailed API usage examples.

## Testing

See `docs/TESTING.md` for testing instructions and coverage reports.

## Agent Workflow

See `docs/AGENT_WORKFLOW.md` for detailed information about the agent's functioning.

## License

This project is for demonstration and educational purposes.

