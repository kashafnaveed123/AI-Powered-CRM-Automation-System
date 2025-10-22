from dotenv import load_dotenv
from agents.graph_flow import WorkflowGraph

# Load environment variables from .env file
load_dotenv()

def main():
    # Initialize the workflow
    workflow = WorkflowGraph()
    
    # Test queries
    test_queries = [
        "Create a new contact for John Doe with email john.doe@example.com",
        "Create a deal for Project X with amount 5000",
    ]
    
    for i, query in enumerate(test_queries, 1):
        print(f"\n{'='*50}")
        print(f"Test {i}: {query}")
        print(f"{'='*50}")
        
        try:
            result = workflow.execute(query)
            print(f"Final Result: {result}")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()