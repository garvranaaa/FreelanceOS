import logging
from backend.config.settings import settings

logger = logging.getLogger(__name__)

class Orchestrator:
    """
    The main coordinator for FreelanceOS.
    It takes user commands, parses intentions, and delegates work to specialized agents.
    """
    def __init__(self):
        self.settings = settings
        logger.info("Initializing FreelanceOS Orchestrator")

    async def process_command(self, user_command: str) -> dict:
        """
        Process an incoming command from the user.
        """
        logger.info(f"Processing command: {user_command}")
        cmd_lower = user_command.lower()
        
        if "invoice" in cmd_lower:
            return {
                "status": "success",
                "agent": "FinanceAgent",
                "response": "Forwarding request to Finance agent for invoice generation..."
            }
        elif "email" in cmd_lower or "client" in cmd_lower:
            return {
                "status": "success",
                "agent": "ClientRelationsAgent",
                "response": "Forwarding request to Client Relations agent..."
            }
        else:
            return {
                "status": "success",
                "agent": "Orchestrator",
                "response": f"Received command: '{user_command}'. How can I help you today?"
            }
