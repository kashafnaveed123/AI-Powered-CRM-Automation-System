#StateGraph to create state flows between agents 
# and END is the constant which marks the function to stop and prevents infinite loop 
from langgraph.graph import StateGraph, END 
from agents.orchestrator_agent import OrchestratorAgent
from agents.hubspot_agent import HubSpotAgent
from agents.email_agent import EmailAgent
import json

class WorkflowGraph:
    def __init__(self):
        # Load API configs
        with open("config/api_config.json", "r") as f:
            config = json.load(f)
        
        # Initialize agents
        self.orchestrator = OrchestratorAgent()
        self.hubspot = HubSpotAgent()
        self.email = EmailAgent()

        # Create stateful graph
        workflow = StateGraph(dict)

        # Define nodes (functions)
        workflow.add_node("orchestrator", self.run_orchestrator)
        workflow.add_node("hubspot", self.run_hubspot)
        workflow.add_node("email", self.run_email)

        # Define edges (flow)
        workflow.add_edge("orchestrator", "hubspot")
        workflow.add_edge("hubspot", "email")
        workflow.add_edge("email", END)

        # Define starting node
        workflow.set_entry_point("orchestrator")

        # Compile graph
        self.graph = workflow.compile()
        
        # Orchestrator Working
    def run_orchestrator(self, state):
        print("Orchestrator analyzing query...")
        query = state.get("query")
        result = self.orchestrator.run(query)
        return {"orchestrator_result": result}
    
        # hubspot working
    def run_hubspot(self, state):
        print("HubSpot Agent performing CRM operation...")
        result = self.hubspot.handle_request(state.get("orchestrator_result"))
        return {"hubspot_result": result}
    
        # Email confirmation and sending process
    def run_email(self, state):
        print("Sending confirmation email...")
        hubspot_result = state.get("hubspot_result", {})
        
        if hubspot_result.get("status") == "success":
            message = f"CRM operation completed successfully: {hubspot_result.get('action')}"
        else:
            message = f"CRM operation failed: {hubspot_result.get('message', 'Unknown error')}"
            
        result = self.email.send_email(
            to_email="111kashafnaveed@gmail.com",
            subject="CRM Operation Completed",
            message=message
        )
        print("Workflow Completed.")
        return {"email_result": result}
    
       # FInal Execution
    def execute(self, query):
        """Convenience method to execute the workflow"""
        return self.graph.invoke({"query": query})