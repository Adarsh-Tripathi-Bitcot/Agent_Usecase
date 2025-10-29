# Agent Workflow Documentation

## Overview

The supervisor agent is the core intelligence of the system, capable of processing natural language queries, understanding context from conversation history, and executing appropriate actions using available tools.

## Architecture

### Agent Components

1. **Supervisor Agent** (`agents/supervisor_agent.py`)
   - Central decision-making component
   - Built using LangGraph's `create_react_agent`
   - Uses ReAct (Reasoning + Acting) pattern for intelligent tool usage
   - Orchestrates tool usage
   - Maintains conversation context with LangGraph's built-in memory
   - Categorizes responses for UI rendering

2. **Tools** (`tools/`)
   - `fetch_account_details`: Retrieves account information
   - `fetch_facility_details`: Retrieves facility information
   - `save_notes`: Stores user notes
   - `fetch_notes`: Retrieves stored notes

3. **Memory** (`memory/conversation_memory.py`)
   - File-based conversation history storage
   - Retrieves previous context
   - Filters by user and account
   - Works alongside LangGraph's built-in MemorySaver

4. **LangGraph Memory** (Built-in)
   - `MemorySaver` checkpointer for agent state
   - Thread-based memory isolation
   - Preserves context across agent invocations
   - Automatic state management

5. **Prompts** (`prompts/agent_prompt.py`)
   - System prompts defining agent behavior
   - Response templates
   - Used as `state_modifier` in create_react_agent

## Agent Workflow

### 1. Request Processing Flow

```
User Request → API Endpoint → Conversation History Retrieval → Agent Processing → Tool Execution → Response Generation → Memory Storage → Response Return
```

### 2. Detailed Step-by-Step

#### Step 1: Request Reception
- User sends request via POST to `/agent` endpoint
- Request includes:
  - `text`: User's query
  - `user_id`: User identifier
  - `account_id`: Account identifier
  - `title`: Request title

#### Step 2: Conversation History Retrieval
- Agent fetches previous conversations for the user
- Filters by account_id if provided
- Limits to most recent 10 messages

#### Step 3: Agent Processing
- Agent receives:
  - Current user input
  - Conversation history
  - User and account context
  
- Agent built with LangGraph's `create_react_agent`:
  - Uses ReAct (Reasoning + Acting) pattern
  - Implements iterative reasoning and tool usage
  - Leverages LangGraph's MemorySaver for state persistence
  - Uses thread-based memory isolation for multi-user support
  
- Agent analyzes input to:
  - Determine intent
  - Select appropriate tools
  - Generate response

#### Step 4: Tool Execution
Based on the intent, agent may invoke:
- `fetch_account_details(account_id)`: When user asks about accounts
- `fetch_facility_details(facility_id)`: When user asks about facilities
- `save_notes(user_id, notes)`: When user wants to save notes
- `fetch_notes(user_id)`: When user requests notes

#### Step 5: Response Generation
- Agent combines tool outputs with context
- Generates natural language response
- Determines `card_key` for UI rendering:
  - `account_overview`: Account-related responses
  - `facility_overview`: Facility-related responses
  - `other`: General queries and notes

#### Step 6: Memory Storage
- Stores interaction in conversation history
- Associates with user_id and account_id
- Timestamps the interaction

#### Step 7: Response Return
Response includes:
- `json_response`: Structured data for frontend
- `final_response`: Human-readable response
- `card_key`: UI rendering category

## Tool Functions

### Fetch Account Details

**Purpose**: Retrieve account information by account ID

**Input**: `account_id` (e.g., "A-011977763")

**Output**: JSON containing account details:
```json
{
  "account_id": "A-011977763",
  "account_name": "Acme Corporation",
  "account_type": "Enterprise",
  "industry": "Manufacturing",
  "status": "Active",
  ...
}
```

**Usage**: User asks "Show me account A-011977763" or "What is the status of account A-011977763?"

### Fetch Facility Details

**Purpose**: Retrieve facility information by facility ID

**Input**: `facility_id` (e.g., "F-001")

**Output**: JSON containing facility details:
```json
{
  "facility_id": "F-001",
  "facility_name": "Acme Headquarters",
  "address": "123 Industrial Way",
  "city": "Chicago",
  "state": "IL",
  "status": "Operational",
  ...
}
```

**Usage**: User asks "What is facility F-001?" or "Tell me about facility F-002"

### Save Notes

**Purpose**: Store user notes

**Input**: 
- `user_id`: User identifier
- `notes`: Note content

**Output**: Confirmation with note_id and timestamp

**Usage**: User says "Save this note: [content]" or "Remember that [information]"

### Fetch Notes

**Purpose**: Retrieve user's stored notes

**Input**: 
- `user_id`: User identifier
- `limit`: Number of notes to retrieve (default: 5)

**Output**: JSON containing user's notes

**Usage**: User asks "Show my notes" or "What did I save earlier?"

## Conversation Context

### Multi-Turn Conversations

The agent maintains context across multiple turns:

**Example 1**: Account-focused conversation
```
User: "Show me account A-011977763"
Agent: [Provides account details]
User: "What facilities does it have?"
Agent: [Looks up facilities for account A-011977763]
```

**Example 2**: Note management
```
User: "Save a note: Meeting scheduled for tomorrow"
Agent: [Saves note, confirms]
User: "What did I just save?"
Agent: [Retrieves and shows the note]
```

### Context Management

- **Short-term memory**: Last 10 messages per conversation
- **Account filtering**: Conversations filtered by account_id
- **User isolation**: Each user's conversations stored separately
- **LangGraph Memory**: Built-in MemorySaver using thread-based checkpoints
- **Thread IDs**: Unique identifiers for maintaining conversation context (format: `user_id_account_id`)

## LangGraph Implementation

### create_react_agent

The agent uses LangGraph's `create_react_agent` which provides:

1. **ReAct Pattern**: Combines reasoning with actions
   - Agent thinks about the problem before acting
   - Iteratively decides which tools to use
   - Continues until the task is complete

2. **Built-in Memory**: 
   - `MemorySaver` checkpointer for state persistence
   - Thread-based memory isolation
   - Automatic checkpoint creation after each step

3. **State Modifier**: 
   - System prompts applied to every agent invocation
   - Ensures consistent behavior across conversations
   - Configured via `state_modifier` parameter

4. **Benefits**:
   - Simpler API compared to AgentExecutor
   - Better memory management
   - Built-in graph visualization
   - Automatic error handling and retry logic

## Card Key Categorization

The agent automatically categorizes responses for UI rendering:

### Account Overview (`account_overview`)
Triggers when:
- User mentions account_id
- User asks about account information
- Response contains account data

### Facility Overview (`facility_overview`)
Triggers when:
- User mentions facility_id
- User asks about facility information
- Response contains facility data

### Other
Default category for:
- General questions
- Note management
- Unclear queries

## Error Handling

### Tool Errors
- If account/facility not found: Returns error JSON
- If note operation fails: Returns error JSON
- Errors logged with context

### Agent Errors
- Parsing errors: Graceful degradation
- API errors: Informative error messages
- All errors logged with full context

## Logging

Each step is logged with:
- User ID and account ID
- Request details
- Tool invocations
- Response status
- Error details (if any)

Logs stored in:
- Console: Real-time colored output
- `logs/app.log`: Persistent storage

## Performance Considerations

1. **Memory Limits**: Conversation history limited to last 10 messages by default
2. **File Storage**: Each user's conversation stored in separate JSON file
3. **Async Processing**: FastAPI handles requests asynchronously
4. **Caching**: Mock data loaded on-demand

## Integration Points

1. **Frontend**: Receives `card_key` to render appropriate UI
2. **Tools**: Extensible architecture for adding new tools
3. **Memory**: Can be extended to support long-term storage
4. **Logging**: Can be integrated with external logging systems

