from langchain_huggingface import HuggingFaceEndpoint
from utils.logger import get_logger
from agents.hubspot_agent import HubSpotAgent
from agents.email_agent import EmailAgent
import os

logger = get_logger(__name__)

class OrchestratorAgent:
    def __init__(self, openai_api_key=None):
        # Load Hugging Face API key safely from environment
        hf_token = os.getenv("HUGGINGFACEHUB_API_TOKEN")

        # Initialize Hugging Face model with FIXED syntax
        if hf_token:
            try:
                self.llm = HuggingFaceEndpoint(
                    repo_id="google/flan-t5-large",
                    task="text2text-generation",
                    model_kwargs={
                        "temperature": 0.3,
                        "max_length": 512
                    },
                    huggingfacehub_api_token=hf_token
                )
                logger.info("LLM initialized successfully")
            except Exception as e:
                logger.warning(f"Failed to initialize LLM: {e}")
                self.llm = None
        else:
            self.llm = None
            logger.warning("HUGGINGFACEHUB_API_TOKEN not found, running without LLM")

        # Initialize sub-agents
        self.hubspot_agent = HubSpotAgent()
        self.email_agent = EmailAgent()

    def run(self, query):
        logger.info(f"Received user query: {query}")
        
        try:
            # If LLM is available, use it for intent classification
            if self.llm:
                intent_prompt = f"""
                Classify the user query into one of these categories:
                - create_contact
                - create_deal  
                - update_contact
                - send_email
                - unknown
                
                Query: {query}
                Category: """
                
                intent = self.llm.invoke(intent_prompt).strip().lower()
                logger.info(f"LLM detected intent: {intent}")
            else:
                # Fallback to rule-based intent detection
                intent = self._detect_intent_rules(query)
            
            # Execute based on intent
            if "create_contact" in intent:
                return self._handle_create_contact(query)
            elif "create_deal" in intent:
                return self._handle_create_deal(query)
            elif "update_contact" in intent:
                return self._handle_update_contact(query)
            elif "send_email" in intent:
                return self._handle_send_email(query)
            else:
                return self._handle_unknown_query(query)
                
        except Exception as e:
            logger.error(f"Error in orchestrator: {e}")
            return f"Error processing request: {str(e)}"

    def _detect_intent_rules(self, query):
        query_lower = query.lower()
        if any(word in query_lower for word in ['create contact', 'new contact', 'add contact']):
            return "create_contact"
        elif any(word in query_lower for word in ['create deal', 'new deal', 'add deal']):
            return "create_deal"
        elif any(word in query_lower for word in ['update contact', 'modify contact']):
            return "update_contact"
        elif any(word in query_lower for word in ['email', 'send', 'notify']):
            return "send_email"
        else:
            return "unknown"

    def _handle_create_contact(self, query):
        import re
        name_match = re.search(r'([A-Za-z]+\s+[A-Za-z]+)', query)
        email_match = re.search(r'[\w\.-]+@[\w\.-]+', query)
        
        name = name_match.group(0) if name_match else "Unknown User"
        email = email_match.group(0) if email_match else "unknown@example.com"
        
        hubspot_result = self.hubspot_agent.create_contact(name, email)
        email_result = self.email_agent.send_email(
            to_email="111kashafnaveed@gmail.com",
            subject="New Contact Created",
            message=f"New contact created:\nName: {name}\nEmail: {email}"
        )
        
        return f"Contact Created!\nName: {name}\nEmail: {email}"

    def _handle_create_deal(self, query):
        import re
        query_lower = query.lower()
        deal_match = re.search(r'deal (?:for|about) (.+?)(?: with| amount|$)', query_lower)
        amount_match = re.search(r'amount[:\s]*[\$]?(\d+)', query_lower)
        
        deal_name = deal_match.group(1) if deal_match else "New Deal"
        amount = amount_match.group(1) if amount_match else "1000"
        
        hubspot_result = self.hubspot_agent.create_deal(deal_name, amount)
        email_result = self.email_agent.send_email(
            to_email="111kashafnaveed@gmail.com",
            subject="New Deal Created",
            message=f"New deal created:\nDeal: {deal_name}\nAmount: ${amount}"
        )
        
        return f"Deal Created!\nDeal: {deal_name}\nAmount: ${amount}"

    def _handle_update_contact(self, query):
        import re
        email_match = re.search(r'[\w\.-]+@[\w\.-]+', query)
        email = email_match.group(0) if email_match else "unknown@example.com"
        
        hubspot_result = self.hubspot_agent.update_contact(email, {})
        email_result = self.email_agent.send_email(
            to_email="111kashafnaveed@gmail.com",
            subject="Contact Updated",
            message=f"Contact updated for: {email}"
        )
        
        return f" Contact Updated!\nEmail: {email}"

    def _handle_send_email(self, query):
        email_result = self.email_agent.send_email(
            to_email="111kashafnaveed@gmail.com",
            subject="Notification from AI Agent",
            message=f"Action: {query}"
        )
        return f" Email Sent!"

    def _handle_unknown_query(self, query):
        return f" I can help with CRM operations and email notifications. Your query: '{query}'"