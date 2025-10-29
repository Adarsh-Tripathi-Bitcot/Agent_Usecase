# API Reference

## Base URL

```
http://localhost:8000
```

## Endpoints

### 1. Root Endpoint

**GET** `/`

Returns basic information about the API.

**Response**:
```json
{
  "message": "Agent Usecase 2 API",
  "version": "1.0.0",
  "status": "running"
}
```

**Example Request**:
```bash
curl http://localhost:8000/
```

### 2. Health Check

**GET** `/health`

Returns the health status of the API.

**Response**:
```json
{
  "status": "healthy"
}
```

**Example Request**:
```bash
curl http://localhost:8000/health
```

### 3. Agent Endpoint

**POST** `/agent`

Main endpoint for processing user requests through the AI agent.

**Request Body**:
```json
{
  "text": "Show me account details for A-011977763",
  "user_id": "USER-001",
  "title": "Account Query",
  "account_id": "A-011977763"
}
```

**Request Fields**:
- `text` (required): The user's input text/query
- `user_id` (required): Unique identifier for the user
- `title` (required): Title of the request
- `account_id` (required): Account identifier

**Response**:
```json
{
  "json_response": {
    "user_id": "USER-001",
    "account_id": "A-011977763",
    "response": "Here are the account details for A-011977763...",
    "card_key": "account_overview"
  },
  "final_response": "Here are the account details for A-011977763...",
  "card_key": "account_overview"
}
```

**Response Fields**:
- `json_response`: Structured response data
  - `user_id`: User identifier
  - `account_id`: Account identifier
  - `response`: Agent's response text
  - `card_key`: UI rendering category
- `final_response`: Human-readable response
- `card_key`: Category for frontend rendering (`account_overview`, `facility_overview`, or `other`)

**Example Request**:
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

**Example Request - Fetch Facility**:
```bash
curl -X POST http://localhost:8000/agent \
  -H "Content-Type: application/json" \
  -d '{
    "text": "What is facility F-001?",
    "user_id": "USER-001",
    "title": "Facility Query",
    "account_id": "A-011977763"
  }'
```

**Example Request - Save Notes**:
```bash
curl -X POST http://localhost:8000/agent \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Save this note: Important meeting scheduled for tomorrow at 2 PM",
    "user_id": "USER-001",
    "title": "Save Note",
    "account_id": "A-011977763"
  }'
```

**Example Request - Fetch Notes**:
```bash
curl -X POST http://localhost:8000/agent \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Show me my recent notes",
    "user_id": "USER-001",
    "title": "Fetch Notes",
    "account_id": "A-011977763"
  }'
```

### 4. Get Conversation History

**GET** `/conversation/{user_id}`

Retrieves conversation history for a specific user.

**Path Parameters**:
- `user_id` (required): User identifier

**Query Parameters**:
- `limit` (optional): Maximum number of messages to retrieve (default: 10)

**Response**:
```json
{
  "user_id": "USER-001",
  "conversations": [
    {
      "timestamp": "2024-01-15T10:30:00",
      "user_input": "Show me account A-011977763",
      "agent_response": "Here are the account details...",
      "account_id": "A-011977763",
      "card_key": "account_overview"
    },
    ...
  ],
  "count": 10
}
```

**Example Request**:
```bash
curl http://localhost:8000/conversation/USER-001
```

**Example Request with Limit**:
```bash
curl "http://localhost:8000/conversation/USER-001?limit=5"
```

### 5. Clear Conversation History

**DELETE** `/conversation/{user_id}`

Clears all conversation history for a user.

**Path Parameters**:
- `user_id` (required): User identifier

**Response**:
```json
{
  "message": "Conversation history cleared for user_id: USER-001"
}
```

**Example Request**:
```bash
curl -X DELETE http://localhost:8000/conversation/USER-001
```

**Error Response (404)**:
```json
{
  "detail": "No conversation history found for user_id: USER-001"
}
```

## Error Responses

### 400 Bad Request
```json
{
  "detail": "Validation error message"
}
```

### 404 Not Found
```json
{
  "detail": "Resource not found"
}
```

### 500 Internal Server Error
```json
{
  "detail": "Internal error message"
}
```

## Python Example Usage

```python
import requests

# Base URL
base_url = "http://localhost:8000"

# Send a request to the agent
response = requests.post(
    f"{base_url}/agent",
    json={
        "text": "Show me account details for A-011977763",
        "user_id": "USER-001",
        "title": "Account Query",
        "account_id": "A-011977763"
    }
)

print(response.json())
```

## JavaScript Example Usage

```javascript
// Fetch account details
const response = await fetch('http://localhost:8000/agent', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    text: 'Show me account details for A-011977763',
    user_id: 'USER-001',
    title: 'Account Query',
    account_id: 'A-011977763'
  })
});

const data = await response.json();
console.log(data);
```

## Card Key Categories

- **`account_overview`**: Account-related responses
- **`facility_overview`**: Facility-related responses
- **`other`**: General queries, notes, and other responses

The frontend can use `card_key` to determine which UI component to render.

## Interactive API Documentation

Access Swagger UI at: `http://localhost:8000/docs`
Access ReDoc at: `http://localhost:8000/redoc`


