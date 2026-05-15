# Design Specification: Warranty Claims Agent

## Overview
The Warranty Claims Agent is a specialized AI assistant designed to help dealers and customers process OEM warranty claims. It automates the intake, eligibility verification, failure analysis, and parts availability checks.

## Architecture
The agent is built using the **ADK (Agent Development Kit)** and deployed on **Vertex AI Agent Runtime**.

### Components
- **Core Agent:** A Gemini-powered agent that orchestrates the claim workflow.
- **Tools:** Specialized Python functions for backend system integration (mocked for this prototype).
- **Deployment:** Managed via `agents-cli` on Vertex AI.

## Workflow
The agent follows a strict 5-step workflow:
1.  **Intake:** Collects Customer ID and Product Serial Number.
2.  **Eligibility Check:** Calls `verify_eligibility` to check warranty status.
3.  **Failure Analysis:** Uses `lookup_part_from_description` to identify the required part.
4.  **Parts Check:** Calls `check_parts_availability` for stock and coverage verification.
5.  **Final Recommendation:** Provides a clear approval, rejection, or backorder status.

## Tools
| Tool Name | Description | Inputs |
|-----------|-------------|--------|
| `verify_eligibility` | Checks if a serial number is under active warranty for a customer. | `customer_id`, `serial_number` |
| `lookup_part_from_description` | Maps a failure description (e.g., "not cooling") to a part number. | `failure_description` |
| `check_parts_availability` | Checks stock levels and warranty coverage for a specific part. | `part_number` |

## Data Models (Mock)
- **Customers/Products:** Tracks ownership and warranty expiry (e.g., SN-100 is active, SN-200 is expired).
- **Parts Catalog:** Tracks inventory and coverage status (e.g., Compressor is covered, External Casing is wear-and-tear).

## Observability
- **Cloud Trace:** Enabled by default for all tool calls and LLM interactions.
- **Telemetry Generation:** A custom script `generate_telemetry.py` is provided to simulate sessions and populate the dashboard.
