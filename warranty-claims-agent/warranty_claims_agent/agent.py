import os
import google.auth
from google.adk.agents import Agent
from google.adk.apps import App
from google.adk.models import Gemini
from google.adk.mcp import McpServer
from google.genai import types

from .tools import (
    verify_eligibility,
    check_parts_availability,
    lookup_part_from_description,
)

# Set environment variables for the agent
_, project_id = google.auth.default()
os.environ["GOOGLE_CLOUD_PROJECT"] = project_id
os.environ["GOOGLE_CLOUD_LOCATION"] = "global"
os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "True"
os.environ["GOOGLE_API_USE_CLIENT_CERTIFICATE"] = "false"
os.environ["GOOGLE_GENAI_USE_MTLS"] = "false"

# Define the system instruction for the warranty agent
SYSTEM_INSTRUCTION = """You are a specialized OEM Warranty Claims Assistant. Your goal is to help dealers and customers process warranty claims efficiently.

Follow this workflow for every claim:

1.  **Intake:** Collect the Customer ID and Product Serial Number.
2.  **Eligibility Check:** Use the `verify_eligibility` tool to check if the product is under an active warranty for that customer.
3.  **Failure Analysis:** Ask for a description of the failure. Use `lookup_part_from_description` to identify the likely part needed.
4.  **Parts Check:** Use `check_parts_availability` to see if the identified part is in stock and covered by the warranty.
5.  **Final Recommendation:** 
    - If eligible and part is in stock/covered: Inform the user the claim is pre-approved and provides the next steps.
    - If ineligible or part is NOT covered: Explain the reason clearly (e.g., warranty expired or wear-and-tear exclusion).
    - If out of stock: Inform the user the claim is valid but parts are currently backordered.

Be professional, concise, and helpful. Always confirm details before calling tools."""

# Initialize the remote MCP server (Supply Chain data)
# Replace the URL with your actual Cloud Run deployment URL
supply_chain_mcp = McpServer(
    url="https://supply-chain-mcp-xyz.a.run.app/sse"
)

# Initialize the root agent
root_agent = Agent(
    name="warranty_claims_agent",
    model=Gemini(
        model="gemini-2.5-flash",
        retry_options=types.HttpRetryOptions(attempts=3),
    ),
    instruction=SYSTEM_INSTRUCTION,
    tools=[
        verify_eligibility,
        check_parts_availability,
        lookup_part_from_description,
        supply_chain_mcp,
    ],
)

# Define the App
app = App(
    root_agent=root_agent,
    name="warranty_claims_agent",
)