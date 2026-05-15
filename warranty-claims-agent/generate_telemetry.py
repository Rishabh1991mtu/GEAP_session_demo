import subprocess
import time

URL = "https://us-east1-aiplatform.googleapis.com/v1/projects/248723897037/locations/us-east1/reasoningEngines/6131158311455686656"

prompts_by_session = [
    # Session 1: Happy path
    [
        "Hello, I'd like to file a warranty claim for a compressor.",
        "Customer ID: C-123, Serial Number: SN-100.",
        "The unit is not cooling."
    ],
    # Session 2: Expired warranty
    [
        "I have a product with SN-200, customer C-456. Can I get a repair?",
        "The casing is dented.",
        "Is that part covered?"
    ],
    # Session 3: Out of stock
    [
        "My machine won't turn on. SN-100, C-123.",
        "Is the control board available?",
        "Can you confirm the next steps?"
    ],
    # Session 4: Direct tool-like queries
    [
        "Check SN-100 and C-123 eligibility.",
        "Search for part needed for 'not cooling'.",
        "Check stock for PART-001."
    ],
    # Session 5: Edge cases / Failures
    [
        "Can I use customer C-999 with SN-100?",
        "What part do I need for a broken screen?",
        "Is PART-003 covered by warranty?"
    ]
]

def run_prompt(prompt, session_id):
    print(f"--- Session: {session_id} | Prompt: {prompt} ---")
    cmd = [
        "agents-cli", "run",
        "--url", URL,
        "--mode", "adk",
        "--session-id", session_id,
        prompt
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Error: {result.stderr}")
    else:
        print(result.stdout)

def main():
    for i, session_prompts in enumerate(prompts_by_session):
        session_id = f"telemetry-test-session-{i+1}-{int(time.time())}"
        for prompt in session_prompts:
            run_prompt(prompt, session_id)
            # Small delay to avoid rate limiting or overlap in traces if any
            time.sleep(1)

if __name__ == "__main__":
    main()
