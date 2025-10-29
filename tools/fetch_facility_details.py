"""Tool to fetch facility details from mock data."""
from langchain.tools import tool
from loguru import logger
import json
from pathlib import Path


@tool
def fetch_facility_details(facility_id: str) -> str:
    """Fetch facility details by facility ID.
    
    Args:
        facility_id: The unique identifier for the facility (e.g., F-001)
        
    Returns:
        A JSON string containing facility information including facility_name,
        address, city, state, facility_type, and other details.
    """
    try:
        logger.info(f"Fetching facility details for facility_id: {facility_id}")
        
        # Load facilities data
        facilities_path = Path("mock_data/facilities.json")
        with open(facilities_path, "r") as f:
            facilities = json.load(f)
        
        # Find the facility
        facility = next(
            (fac for fac in facilities if fac["facility_id"] == facility_id),
            None
        )
        
        if facility:
            logger.success(f"Successfully fetched facility details for {facility_id}")
            return json.dumps(facility, indent=2)
        else:
            logger.warning(f"Facility not found: {facility_id}")
            return json.dumps({
                "error": f"Facility {facility_id} not found",
                "facility_id": facility_id
            })
            
    except Exception as e:
        logger.error(f"Error fetching facility details: {str(e)}")
        return json.dumps({
            "error": str(e),
            "facility_id": facility_id
        })


