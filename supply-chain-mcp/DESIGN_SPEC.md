# DESIGN_SPEC.md

## Overview
A Model Context Protocol (MCP) server that provides mocked supply chain data (inventory, shipments, and supplier status) to an AI agent. This allows the agent to answer queries about supply chain health, track shipments, and identify potential bottlenecks using simulated data.

## Example Use Cases
- **Inventory Check:** "What is the current stock level of SKU-123 in the warehouse?"
- **Shipment Tracking:** "Where is shipment #SHP-987 right now?"
- **Supplier Health:** "Are there any delays reported by our primary electronics supplier?"

## Tools Required
- `get_inventory(sku: str)`: Returns mocked inventory levels and location for a given SKU.
- `track_shipment(shipment_id: str)`: Returns status, current location, and ETA for a shipment.
- `get_supplier_status(supplier_name: str)`: Returns the operational status and any active alerts for a supplier.

## Constraints & Safety Rules
- The server will only provide mocked data for this prototype.
- No real-time external API calls are required for the initial mockup.
- The agent should clearly state if data is unavailable for a specific query.

## Success Criteria
- The MCP server is successfully deployed to **Agent Runtime**.
- An AI agent can successfully call the tools and retrieve mocked supply chain data.
- The system handles invalid SKUs or Shipment IDs gracefully.

## Reference Samples
- `genmedia-for-commerce`: For general MCP tool implementation patterns.
- `adk-ae-oauth`: For Agent Runtime deployment patterns (though auth is minimal for this mockup).
