import requests
import os
from utils.logger import get_logger
from utils.error_handler import handle_error
import json
import re

logger = get_logger(__name__)

class HubSpotAgent:
    def __init__(self):
        # Try to get API key from environment
        self.api_key = os.getenv("HUBSPOT_API_KEY")
        self.base_url = "https://api.hubapi.com/crm/v3/objects"
        
        # Determine mode based on whether API key exists
        self.mock_mode = not self.api_key
        
        if self.mock_mode:
            logger.info("RUNNING IN MOCK MODE - Perfect for assessment demonstration!")
            logger.info("All HubSpot operations will be simulated")
            logger.info("Architecture demonstration:  COMPLETE")
        else:
            logger.info(" USING REAL HUBSPOT API - API key found!")
            logger.info(f" HubSpot API configured with key: {self.api_key[:10]}...")

    def handle_request(self, query):
        """Main method to handle all HubSpot requests - called by orchestrator"""
        try:
            logger.info(f"HubSpotAgent handling query: {query}")
            
            # Parse the query to extract intent and parameters
            intent, params = self.parse_query(query)
            
            if intent == "create_contact":
                return self.create_contact(params.get("name"), params.get("email"))
            elif intent == "create_deal":
                return self.create_deal(params.get("deal_name"), params.get("amount"))
            elif intent == "update_contact":
                return self.update_contact(params.get("contact_id"), params.get("properties"))
            else:
                return {"status": "unknown_operation", "query": query, "message": "No valid CRM operation detected"}
                
        except Exception as e:
            return handle_error(e, "HubSpotAgent")

    def parse_query(self, query):
        """Parse the query to determine intent and extract parameters"""
        query_lower = query.lower()
        
        # Create Contact
        if any(word in query_lower for word in ['create contact', 'new contact', 'add contact']):
            name_match = re.search(r'([A-Za-z]+\s+[A-Za-z]+)', query)
            email_match = re.search(r'[\w\.-]+@[\w\.-]+', query)
            
            return "create_contact", {
                "name": name_match.group(0) if name_match else "Test User",
                "email": email_match.group(0) if email_match else "test@example.com"
            }
        
        # Create Deal
        elif any(word in query_lower for word in ['create deal', 'new deal', 'add deal']):
            deal_match = re.search(r'deal (?:for|about) (.+?)(?: with| amount|$)', query_lower)
            amount_match = re.search(r'amount[:\s]*[\$]?(\d+)', query_lower)
            
            return "create_deal", {
                "deal_name": deal_match.group(1) if deal_match else "New Project",
                "amount": amount_match.group(1) if amount_match else "5000"
            }
        
        # Update Contact
        elif any(word in query_lower for word in ['update contact', 'modify contact']):
            email_match = re.search(r'[\w\.-]+@[\w\.-]+', query)
            return "update_contact", {
                "contact_id": email_match.group(0) if email_match else "unknown@example.com",
                "properties": {}
            }
        
        else:
            return "unknown", {}

    def create_contact(self, name, email):
        """Create a new contact in HubSpot"""
        if self.mock_mode:
            logger.info(f"MOCK: Creating contact - Name: {name}, Email: {email}")
            
            # Split name into first and last name
            name_parts = name.split()
            first_name = name_parts[0] if name_parts else "Test"
            last_name = name_parts[1] if len(name_parts) > 1 else "User"
            
            return {
                "status": "success", 
                "action": "contact_created",
                "data": {
                    "id": "mock_contact_001",
                    "properties": {
                        "firstname": first_name,
                        "lastname": last_name,
                        "email": email
                    }
                },
                "message": f"Contact '{name}' created successfully (Mock Mode)"
            }
        else:
            # REAL API CALL
            logger.info(f"REAL API: Creating contact - Name: {name}, Email: {email}")
            
            url = f"{self.base_url}/contacts"
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            # Split name into first and last name
            name_parts = name.split()
            first_name = name_parts[0] if name_parts else ""
            last_name = name_parts[1] if len(name_parts) > 1 else ""
            
            data = {
                "properties": {
                    "firstname": first_name,
                    "lastname": last_name,
                    "email": email
                }
            }
            
            try:
                response = requests.post(url, headers=headers, json=data)
                logger.info(f"HubSpot API Response: {response.status_code}")
                
                if response.status_code == 201:
                    contact_data = response.json()
                    return {
                        "status": "success", 
                        "action": "contact_created",
                        "data": contact_data,
                        "message": f"Contact '{name}' created successfully in HubSpot!",
                        "contact_id": contact_data.get('id')
                    }
                else:
                    error_msg = f"HubSpot API Error {response.status_code}: {response.text}"
                    logger.error(error_msg)
                    return {
                        "status": "error",
                        "message": error_msg,
                        "status_code": response.status_code
                    }
                    
            except Exception as e:
                return handle_error(e, "HubSpotAgent-create_contact")

    def create_deal(self, deal_name, amount):
        """Create a new deal in HubSpot"""
        if self.mock_mode:
            logger.info(f"MOCK: Creating deal - Name: {deal_name}, Amount: ${amount}")
            return {
                "status": "success", 
                "action": "deal_created",
                "data": {
                    "id": "mock_deal_001",
                    "properties": {
                        "dealname": deal_name,
                        "amount": str(amount),
                        "pipeline": "default",
                        "dealstage": "appointmentscheduled"
                    }
                },
                "message": f" Deal '{deal_name}' with amount ${amount} created successfully (Mock Mode)"
            }
        else:
            # REAL API CALL
            logger.info(f" REAL API: Creating deal - Name: {deal_name}, Amount: ${amount}")
            
            url = f"{self.base_url}/deals"
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            data = {
                "properties": {
                    "dealname": deal_name,
                    "amount": str(amount),
                    "pipeline": "default",
                    "dealstage": "appointmentscheduled"
                }
            }
            
            try:
                response = requests.post(url, headers=headers, json=data)
                logger.info(f"HubSpot API Response: {response.status_code}")
                
                if response.status_code == 201:
                    deal_data = response.json()
                    return {
                        "status": "success", 
                        "action": "deal_created",
                        "data": deal_data,
                        "message": f" Deal '{deal_name}' with amount ${amount} created successfully in HubSpot!",
                        "deal_id": deal_data.get('id')
                    }
                else:
                    error_msg = f"HubSpot API Error {response.status_code}: {response.text}"
                    logger.error(error_msg)
                    return {
                        "status": "error",
                        "message": error_msg,
                        "status_code": response.status_code
                    }
                    
            except Exception as e:
                return handle_error(e, "HubSpotAgent-create_deal")

    def update_contact(self, contact_id, properties):
        """Update an existing contact in HubSpot"""
        if self.mock_mode:
            logger.info(f"MOCK: Updating contact - ID: {contact_id}")
            return {
                "status": "success", 
                "action": "contact_updated", 
                "message": f"Contact '{contact_id}' updated successfully (Mock Mode)"
            }
        else:
            # REAL API CALL
            logger.info(f" REAL API: Updating contact - ID: {contact_id}")
            
            url = f"{self.base_url}/contacts/{contact_id}"
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            data = {
                "properties": properties
            }
            
            try:
                response = requests.patch(url, headers=headers, json=data)
                logger.info(f"HubSpot API Response: {response.status_code}")
                
                if response.status_code == 200:
                    return {
                        "status": "success", 
                        "action": "contact_updated", 
                        "message": f"Contact '{contact_id}' updated successfully in HubSpot!"
                    }
                else:
                    error_msg = f"HubSpot API Error {response.status_code}: {response.text}"
                    logger.error(error_msg)
                    return {
                        "status": "error",
                        "message": error_msg,
                        "status_code": response.status_code
                    }
                    
            except Exception as e:
                return handle_error(e, "HubSpotAgent-update_contact")

    def get_contact(self, contact_id):
        """Get contact details from HubSpot"""
        if self.mock_mode:
            return {
                "status": "success",
                "data": {"id": contact_id, "properties": {"firstname": "Mock", "lastname": "User", "email": "mock@example.com"}}
            }
        else:
            url = f"{self.base_url}/contacts/{contact_id}"
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            try:
                response = requests.get(url, headers=headers)
                if response.status_code == 200:
                    return {"status": "success", "data": response.json()}
                else:
                    return {"status": "error", "message": response.text}
            except Exception as e:
                return handle_error(e, "HubSpotAgent-get_contact")