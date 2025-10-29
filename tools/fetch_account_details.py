"""Tool to fetch account details from mock data."""
from langchain.tools import tool
from loguru import logger
import json
from pathlib import Path


@tool
def fetch_account_details(account_id: str) -> str:
    """Fetch account details by account ID.
    
    Args:
        account_id: The unique identifier for the account (e.g., A-011977763)
        
    Returns:
        A JSON string containing account information including account_name,
        account_type, industry, status, and other details.
    """
    try:
        logger.info(f"Fetching account details for account_id: {account_id}")
        
        # Load accounts data
        accounts_path = Path("mock_data/accounts.json")
        with open(accounts_path, "r") as f:
            accounts = json.load(f)
        
        # Find the account
        account = next(
            (acc for acc in accounts if acc["account_id"] == account_id),
            None
        )
        
        if account:
            logger.success(f"Successfully fetched account details for {account_id}")
            return json.dumps(account, indent=2)
        else:
            logger.warning(f"Account not found: {account_id}")
            return json.dumps({
                "error": f"Account {account_id} not found",
                "account_id": account_id
            })
            
    except Exception as e:
        logger.error(f"Error fetching account details: {str(e)}")
        return json.dumps({
            "error": str(e),
            "account_id": account_id
        })


