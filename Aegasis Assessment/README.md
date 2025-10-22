## AI-Powered CRM Automation System

# Project Overview
An intelligent multi-agent workflow automation system that processes natural language queries to perform CRM operations in HubSpot and send email notifications. Built with a sophisticated agent-based architecture using LangGraph for orchestration.

# Key Features
-> Multi-Agent Architecture: Three specialized agents working in coordination

-> Natural Language Processing: Understands user intent from plain English queries

-> HubSpot CRM Integration: Creates and manages contacts & deals dynamically

-> Automated Email Notifications: Sends confirmation emails for all operations

-> Stateful Workflow Management: LangGraph-powered execution pipeline

-> Error Handling & Resilience: Graceful fallbacks and comprehensive logging

## System Architecture


# Agent           |  Responsibility                  |  Key Capabilities
\# Orchestrator Agent| Query analysis & task delegation | Intent detection,params extraction,workflow coordination
\# HubSpot Agent     |	CRM operations	                 | Contact creation, Deal management, API |\# integration
\# Email Agent       |	Notification system              |	Email sending, Template management, Delivery tracking


## Technology Stack
> Framework: LangChain + LangGraph
>LLM: HuggingFace Hub (Google FLAN-T5)
>CRM: HubSpot REST API
>Email: SendGrid API
>Language: Python 3.11+
>Configuration: JSON + Environment Variables


## Installation & Setup

# Prerequisites
Python 3.11+
HubSpot Developer Account
SendGrid Account


1. Clone & Setup Environment
git clone <repository-url>
cd Aegasis-Assessment
python -m venv venv
venv\Scripts\activate  # Windows

2. Install Dependencies
pip install -r requirements.txt

3. Configuration
HUBSPOT_API_KEY=pat_na1_your_hubspot_key
SENDGRID_API_KEY=your_sendgrid_key
HUGGINGFACEHUB_API_TOKEN=your_hf_token

=> Create config/api_config.json:
{
    "hubspot_api_key": "YOUR_HUBSPOT_API_KEY",
    "email_service": {
        "api_key": "YOUR_SENDGRID_API_KEY",
        "from_email": "noreply@yourdomain.com"
    }
}

4. Project Structure

Aegasis-Assessment/
├── agents/
│   ├── orchestrator_agent.py    # Main coordinator
│   ├── hubspot_agent.py         # CRM operations
│   ├── email_agent.py           # Notification system
│   └── graph_flow.py            # Workflow orchestration
├── utils/
│   ├── logger.py                # Logging configuration
│   └── error_handler.py         # Error management
├── config/
│   └── api_config.json          # Service configurations
├── main.py                      # Application entry point
└── requirements.txt             # Dependencies


## Usage Examples

# Basic Operations
from agents.graph_flow import WorkflowGraph

workflow = WorkflowGraph()

# Create a contact
result = workflow.execute("Create contact for John Doe with email john@example.com")

# Create a deal
result = workflow.execute("Create deal for Project Alpha with amount $5000")

# Update contact
result = workflow.execute("Update contact for john@example.com")

# Sample Output
Contact Created Successfully!
Name: John Doe
Email: john@example.com
HubSpot: Contact 'John Doe' created successfully
Email:  Email notification sent to admin@example.com


## Core Implementation Details
# Orchestrator Agent
-> Intent Recognition: Pattern matching and LLM-based classification
->Dynamic Payload Preparation: Extracts parameters from natural language
->Workflow Coordination: Manages agent execution sequence

# HubSpot Agent
-> API Integration: RESTful communication with HubSpot CRM
-> Operation Support: Contact creation, Deal management, Updates
-> Mock Mode: Fallback simulation for development/demo

# Email Agent
-> Template System: Pre-formatted notification templates
-> Service Integration: SendGrid API with error handling
-> Delivery Tracking: Status monitoring and logging

# Workflow Graph
-> State Management: Shared context between agents
->Execution Pipeline: Sequential agent coordination
->Error Propagation: Graceful failure handling

## API Endpoints Utilized
# HubSpot API

POST /crm/v3/objects/contacts - Create contacts

POST /crm/v3/objects/deals - Create deals

PATCH /crm/v3/objects/contacts/{id} - Update contacts


## Error Handling & Resilience
-> API Failure Recovery: Automatic fallback to mock mode
-> Input Validation: Parameter extraction with defaults
-> Comprehensive Logging: Structured logging for debugging
-> Graceful Degradation: Continued operation with reduced functionality

## Performance Features
-> Modular Design: Independent agent components
-> Scalable Architecture: Easy to extend with new agents
-> Configuration Driven: Externalized API settings
-> Comprehensive Testing: Mock modes for reliable demos

## Future Enhancements
> Advanced NLP with transformer models
> Support for additional CRM platforms
> Real-time dashboard for operations
> Advanced email templates with dynamic content
> Webhook integrations for event-driven workflows
> Multi-language support for queries


## Hope so this finds you well