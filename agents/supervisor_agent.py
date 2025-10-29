"""Supervisor agent implementation using LangGraph."""
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver
from loguru import logger
from typing import List, Dict, Any, Optional
import json
import uuid

from config.config import settings
from tools import (
    fetch_account_details,
    fetch_facility_details,
    save_notes,
    fetch_notes,
)
from prompts.agent_prompt import AGENT_SYSTEM_PROMPT


class SupervisorAgent:
    """Supervisor agent with access to all tools."""
    
    def __init__(self):
        """Initialize the supervisor agent."""
        self.llm = ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0.7,
            api_key=settings.openai_api_key
        )
        
        # Gather all tools
        self.tools = [
            fetch_account_details,
            fetch_facility_details,
            save_notes,
            fetch_notes,
        ]
        
        # Create memory for LangGraph
        self.memory = MemorySaver()
        
        # Create the agent using LangGraph's create_react_agent with memory
        self.agent = create_react_agent(
            model=self.llm,
            tools=self.tools,
            state_modifier=AGENT_SYSTEM_PROMPT,
            checkpointer=self.memory  # Enable LangGraph's built-in memory
        )
        
        logger.info("SupervisorAgent initialized successfully with create_react_agent and LangGraph memory")
    
    def process(
        self,
        user_input: str,
        conversation_history: Optional[List[Dict[str, Any]]] = None,
        user_id: Optional[str] = None,
        account_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """Process user input and return strict response payload.
        
        Args:
            user_input: The user's message
            conversation_history: Previous conversation messages
            user_id: User identifier
            account_id: Account identifier
            
        Returns:
            Dict with keys: conversation_id, final_response, card_key,
            account_overview, rewards_overview, facility_overview,
            order_overview, note_overview
        """
        try:
            logger.info(f"Processing user input for user_id: {user_id}")
            
            # Build messages with conversation history
            messages = []
            
            # Add system message
            messages.append(SystemMessage(content=AGENT_SYSTEM_PROMPT))
            
            # Add conversation history if available
            if conversation_history:
                for msg in conversation_history:
                    messages.append(HumanMessage(content=msg.get("user_input", "")))
                    messages.append(AIMessage(content=msg.get("agent_response", "")))
            
            # Add current user input
            messages.append(HumanMessage(content=user_input))
            
            # Create a unique thread ID for this conversation
            # Using user_id and account_id to maintain context
            thread_id = f"{user_id}_{account_id}" if user_id and account_id else str(uuid.uuid4())
            
            # Invoke the agent with messages and thread ID for LangGraph memory
            result = self.agent.invoke(
                {"messages": messages},
                {"configurable": {"thread_id": thread_id}}
            )
            
            # Extract the response from the last message
            agent_response = ""
            if isinstance(result, dict) and "messages" in result:
                last_message = result["messages"][-1]
                if hasattr(last_message, 'content'):
                    agent_response = last_message.content
                elif isinstance(last_message, str):
                    agent_response = last_message
            elif isinstance(result, str):
                agent_response = result
            else:
                # Try to extract from output key
                agent_response = result.get("output", str(result))
            
            # Determine card_key based on overview rules
            card_key = self._determine_card_key(user_input, agent_response)
            
            # Generate conversation_id
            conversation_id = str(uuid.uuid4())
            
            # Build overview payloads based on card_key
            account_overview: List[Dict[str, Any]] = []
            rewards_overview: Optional[Dict[str, Any]] = None
            facility_overview: Optional[List[Dict[str, Any]]] = None
            order_overview: Optional[Dict[str, Any]] = None
            note_overview: List[Dict[str, Any]] = []
            
            if card_key == "account_overview" and account_id:
                mapped = self._map_account_overview(account_id)
                if mapped:
                    account_overview = [mapped]
            elif card_key == "facility_overview":
                facility_id = self._extract_facility_id(user_input, agent_response)
                if facility_id:
                    mapped_fac = self._map_facility_overview(facility_id)
                    if mapped_fac:
                        facility_overview = [mapped_fac]
            elif card_key == "notes_overview":
                # Optional: populate recent notes; keep empty list if none
                note_overview = []
            
            # Create structured response (strict schema)
            response = {
                "conversation_id": conversation_id,
                "final_response": agent_response,
                "card_key": card_key,
                "account_overview": account_overview,
                "rewards_overview": rewards_overview,
                "facility_overview": facility_overview,
                "order_overview": order_overview,
                "note_overview": note_overview,
            }
            
            logger.success(f"Successfully processed user input")
            return response
            
        except Exception as e:
            logger.error(f"Error processing user input: {str(e)}")
            return {
                "conversation_id": str(uuid.uuid4()),
                "final_response": f"I apologize, but I encountered an error: {str(e)}",
                "card_key": "other",
                "account_overview": [],
                "rewards_overview": None,
                "facility_overview": None,
                "order_overview": None,
                "note_overview": []
            }
    
    def _determine_card_key(self, user_input: str, response: str) -> str:
        """Determine the card_key based on user input and response.
        
        Args:
            user_input: User's input text
            response: Agent's response
            
        Returns:
            Card key for UI rendering
        """
        user_input_lower = user_input.lower()
        response_lower = response.lower()
        
        # Explicit overview intents
        if any(phrase in user_input_lower for phrase in [
            "account overview", "show account overview", "account details", "show account", "account information", "account info"
        ]):
            return "account_overview"
        if any(phrase in user_input_lower for phrase in [
            "facility overview", "show facility overview", "facility details", "show facility", "facility information", "facility info"
        ]):
            return "facility_overview"
        if any(phrase in user_input_lower for phrase in [
            "notes overview", "show notes", "my notes", "list notes", "get notes"
        ]):
            return "notes_overview"
        
        # Everything else (follow-ups/greetings/specifics)
        return "other"

    def _map_account_overview(self, account_id: str) -> Optional[Dict[str, Any]]:
        """Map mock account data to strict account_overview schema."""
        try:
            from pathlib import Path
            accounts_path = Path("mock_data/accounts.json")
            if not accounts_path.exists():
                return None
            with open(accounts_path, "r") as f:
                accounts = json.load(f)
            account = next((a for a in accounts if a.get("account_id") == account_id), None)
            if not account:
                return None
            # Map available fields; use defaults for missing ones
            return {
                "account_id": account.get("account_id", ""),
                "name": account.get("account_name", ""),
                "status": account.get("status", ""),
                "is_tna": False,
                "created_at": account.get("created_date", ""),
                "pricing_model": "ACCOUNT_LOYALTY",
                "address_line1": account.get("address_line1", account.get("address", "")),
                "address_line2": account.get("address_line2", ""),
                "address_city": account.get("city", ""),
                "address_state": account.get("state", ""),
                "address_postal_code": account.get("zip_code", ""),
                "address_country": account.get("country", ""),
                "total_amount_due": 0.0,
                "total_amount_due_this_week": 0.0,
                "current_balance": account.get("current_balance", 0),
                "pending_balance": account.get("pending_balance", 0),
                "current_tier": account.get("current_tier", "Member"),
                "next_tier": account.get("next_tier", "silver"),
                "points_to_next_tier": account.get("points_to_next_tier", 40),
                "quarter_end_date": account.get("quarter_end_date", ""),
                "free_vials_available": account.get("free_vials_available", 0),
                "rewards_required_for_next_free_vial": account.get("rewards_required_for_next_free_vial", 9),
                "rewards_redeemed_towards_next_free_vial": account.get("rewards_redeemed_towards_next_free_vial", 0),
                "rewards_status": account.get("rewards_status", ""),
                "rewards_updated_at": account.get("rewards_updated_at", ""),
                "evolux_level": account.get("evolux_level", "LEVEL_0"),
            }
        except Exception as e:
            logger.error(f"Error mapping account overview: {str(e)}")
            return None

    def _extract_facility_id(self, user_input: str, response: str) -> Optional[str]:
        """Extract facility id like F-001 from input/response."""
        import re
        for text in (user_input, response):
            m = re.search(r"F-\d+", text or "")
            if m:
                return m.group(0)
        return None

    def _map_facility_overview(self, facility_id: str) -> Optional[Dict[str, Any]]:
        """Map mock facility data to a facility overview entry."""
        try:
            from pathlib import Path
            facilities_path = Path("mock_data/facilities.json")
            if not facilities_path.exists():
                return None
            with open(facilities_path, "r") as f:
                facilities = json.load(f)
            fac = next((f for f in facilities if f.get("facility_id") == facility_id), None)
            if not fac:
                return None
            return {
                "facility_id": fac.get("facility_id", ""),
                "facility_name": fac.get("facility_name", ""),
                "address": fac.get("address", ""),
                "city": fac.get("city", ""),
                "state": fac.get("state", ""),
                "zip_code": fac.get("zip_code", ""),
                "country": fac.get("country", ""),
                "facility_type": fac.get("facility_type", ""),
                "size_sqft": fac.get("size_sqft", 0),
                "status": fac.get("status", ""),
                "contact_person": fac.get("contact_person", ""),
            }
        except Exception as e:
            logger.error(f"Error mapping facility overview: {str(e)}")
            return None


# Global agent instance
supervisor_agent = SupervisorAgent()

