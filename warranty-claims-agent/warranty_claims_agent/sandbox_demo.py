import os
import google.auth
from google.adk.agents import Agent
from google.adk.apps import App
from google.adk.models import Gemini
from google.adk.tools.code_execution import code_execution

# 1. Setup Authentication and Environment
_, project_id = google.auth.default()
os.environ["GOOGLE_CLOUD_PROJECT"] = project_id
os.environ["GOOGLE_CLOUD_LOCATION"] = "us-central1"
os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "True"

# 2. Define the System Instruction
# We explicitly tell the agent it can use Python for technical tasks.
SYSTEM_INSTRUCTION = """You are a technical analyst. 
If a user asks for complex calculations, data visualizations, or data processing, 
write and run Python code using your code execution tool to find the answer."""

# 3. Initialize the Agent with the code_execution tool
# The 'code_execution' tool is the bridge to the Vertex AI sandbox.
analyst_agent = Agent(
    name="sandbox_analyst_agent",
    model=Gemini(
        model="gemini-2.0-flash-exp",
    ),
    instruction=SYSTEM_INSTRUCTION,
    tools=[code_execution], # This enables the sandbox environment
)

# 4. Wrap in an ADK App
app = App(
    root_agent=analyst_agent,
    name="code_sandbox_demo",
)

if __name__ == "__main__":
    # Example usage:
    # If you ask: "Calculate the first 10 numbers of the Fibonacci sequence"
    # The agent will generate Python code, run it in the sandbox, and return the result.
    from google.adk.cli.playground import run_playground
    run_playground(app)
