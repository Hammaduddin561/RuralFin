"""
Mock Agent Database for RuralFin Verify
Simulates a database of verified agents/middlemen
"""

# Mock agent database (5-10 agents as per skeleton requirement)
AGENT_DATABASE = {
    "AGENT001": {
        "id": "AGENT001",
        "name": "Rajesh Kumar",
        "type": "Bank Agent",
        "verified": True,
        "trust_score": 95,
        "license": "VALID",
        "location": "Mumbai, Maharashtra",
        "languages": ["Hindi", "English", "Marathi"],
        "registered_date": "2024-01-15",
        "last_verified": "2025-09-01"
    },
    "AGENT002": {
        "id": "AGENT002",
        "name": "Priya Sharma",
        "type": "Microfinance Agent",
        "verified": True,
        "trust_score": 88,
        "license": "VALID",
        "location": "Delhi",
        "languages": ["Hindi", "English"],
        "registered_date": "2024-03-20",
        "last_verified": "2025-08-15"
    },
    "AGENT003": {
        "id": "AGENT003",
        "name": "Suresh Patel",
        "type": "Insurance Agent",
        "verified": False,
        "trust_score": 45,
        "license": "EXPIRED",
        "location": "Ahmedabad, Gujarat",
        "languages": ["Gujarati", "Hindi"],
        "registered_date": "2023-06-10",
        "last_verified": "2024-12-01"
    },
    "AGENT004": {
        "id": "AGENT004",
        "name": "Lakshmi Reddy",
        "type": "Banking Correspondent",
        "verified": True,
        "trust_score": 92,
        "license": "VALID",
        "location": "Hyderabad, Telangana",
        "languages": ["Telugu", "Hindi", "English"],
        "registered_date": "2024-02-05",
        "last_verified": "2025-09-10"
    },
    "AGENT005": {
        "id": "AGENT005",
        "name": "Mohammed Ali",
        "type": "Loan Agent",
        "verified": True,
        "trust_score": 78,
        "license": "VALID",
        "location": "Lucknow, Uttar Pradesh",
        "languages": ["Hindi", "Urdu", "English"],
        "registered_date": "2024-04-12",
        "last_verified": "2025-07-20"
    },
    "AGENT006": {
        "id": "AGENT006",
        "name": "Fatima Begum",
        "type": "Government Scheme Agent",
        "verified": True,
        "trust_score": 98,
        "license": "VALID",
        "location": "Kolkata, West Bengal",
        "languages": ["Bengali", "Hindi", "English"],
        "registered_date": "2023-11-08",
        "last_verified": "2025-09-25"
    },
    "AGENT007": {
        "id": "AGENT007",
        "name": "Vijay Singh",
        "type": "Insurance Agent",
        "verified": False,
        "trust_score": 35,
        "license": "SUSPENDED",
        "location": "Jaipur, Rajasthan",
        "languages": ["Hindi", "Rajasthani"],
        "registered_date": "2023-08-15",
        "last_verified": "2024-10-05",
        "fraud_flags": ["Multiple complaints", "License suspended"]
    },
    "AGENT008": {
        "id": "AGENT008",
        "name": "Anjali Nair",
        "type": "Rural Banking Agent",
        "verified": True,
        "trust_score": 90,
        "license": "VALID",
        "location": "Kochi, Kerala",
        "languages": ["Malayalam", "Tamil", "English"],
        "registered_date": "2024-01-20",
        "last_verified": "2025-08-30"
    },
    "AGENT009": {
        "id": "AGENT009",
        "name": "Ramesh Yadav",
        "type": "Pension Agent",
        "verified": True,
        "trust_score": 85,
        "license": "VALID",
        "location": "Patna, Bihar",
        "languages": ["Hindi", "Bhojpuri"],
        "registered_date": "2024-05-03",
        "last_verified": "2025-09-05"
    },
    "AGENT010": {
        "id": "AGENT010",
        "name": "Kavita Deshmukh",
        "type": "SHG Coordinator",
        "verified": True,
        "trust_score": 94,
        "license": "VALID",
        "location": "Pune, Maharashtra",
        "languages": ["Marathi", "Hindi", "English"],
        "registered_date": "2023-12-10",
        "last_verified": "2025-09-12"
    }
}


def verify_agent_by_id(agent_id):
    """
    Verify agent by ID
    
    Args:
        agent_id (str): Agent ID (e.g., "AGENT001")
    
    Returns:
        dict: Agent verification result
    """
    agent_id = agent_id.upper().strip()
    
    if agent_id in AGENT_DATABASE:
        agent = AGENT_DATABASE[agent_id]
        
        if agent["verified"] and agent["license"] == "VALID":
            return {
                "status": "verified",
                "message": f"Agent verified. Safe to proceed.",
                "agent": agent,
                "voice_response_en": f"Agent {agent['name']} is verified and safe to proceed.",
                "voice_response_hi": f"एजेंट {agent['name']} सत्यापित है। आप आगे बढ़ सकते हैं।"
            }
        else:
            fraud_info = agent.get("fraud_flags", [])
            warning_msg = f"Warning: This agent is not registered. License: {agent['license']}"
            if fraud_info:
                warning_msg += f". Alerts: {', '.join(fraud_info)}"
            
            return {
                "status": "warning",
                "message": warning_msg,
                "agent": agent,
                "voice_response_en": f"Warning: Agent {agent['name']} is not properly registered. Please verify their credentials.",
                "voice_response_hi": f"चेतावनी: एजेंट {agent['name']} ठीक से पंजीकृत नहीं है। कृपया उनके विवरण की जांच करें।"
            }
    else:
        return {
            "status": "not_found",
            "message": f"Warning: Agent ID '{agent_id}' is not registered.",
            "agent": None,
            "voice_response_en": "Warning: This agent is not registered in our system. Please do not proceed.",
            "voice_response_hi": "चेतावनी: यह एजेंट हमारे सिस्टम में पंजीकृत नहीं है। कृपया आगे न बढ़ें।"
        }


def verify_agent_by_name(agent_name):
    """
    Verify agent by name (case-insensitive search)
    
    Args:
        agent_name (str): Agent name
    
    Returns:
        dict: Agent verification result
    """
    agent_name = agent_name.lower().strip()
    
    for agent_id, agent in AGENT_DATABASE.items():
        if agent["name"].lower() == agent_name:
            return verify_agent_by_id(agent_id)
    
    # Partial name match
    matches = []
    for agent_id, agent in AGENT_DATABASE.items():
        if agent_name in agent["name"].lower():
            matches.append(agent)
    
    if len(matches) == 1:
        return verify_agent_by_id(matches[0]["id"])
    elif len(matches) > 1:
        return {
            "status": "multiple_matches",
            "message": f"Multiple agents found with name '{agent_name}'. Please provide agent ID.",
            "matches": matches,
            "voice_response_en": f"Multiple agents found. Please provide the exact agent ID.",
            "voice_response_hi": "कई एजेंट मिले। कृपया सटीक एजेंट आईडी प्रदान करें।"
        }
    else:
        return {
            "status": "not_found",
            "message": f"Warning: Agent '{agent_name}' is not registered.",
            "agent": None,
            "voice_response_en": "Warning: This agent is not registered in our system.",
            "voice_response_hi": "चेतावनी: यह एजेंट हमारे सिस्टम में पंजीकृत नहीं है।"
        }


def get_all_agents():
    """
    Get list of all agents
    
    Returns:
        list: List of all agents
    """
    return list(AGENT_DATABASE.values())


def get_agent_trust_score(agent_id):
    """
    Get trust score for an agent
    
    Args:
        agent_id (str): Agent ID
    
    Returns:
        int: Trust score (0-100) or None if not found
    """
    agent_id = agent_id.upper().strip()
    if agent_id in AGENT_DATABASE:
        return AGENT_DATABASE[agent_id]["trust_score"]
    return None
