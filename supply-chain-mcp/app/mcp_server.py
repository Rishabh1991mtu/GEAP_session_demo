import asyncio
import logging
import os

import mcp.types as types
from flask import Flask, jsonify, request
from mcp.server import Server

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("supply-chain-mcp")

# Initialize core MCP Server
server = Server("supply-chain-mcp")

# 1. Define Tool Discovery
@server.list_tools()
async def handle_list_tools():
    return [
        types.Tool(
            name="get_inventory",
            description="Returns mocked inventory levels and location for a given SKU.",
            inputSchema={
                "type": "object",
                "properties": {
                    "sku": {"type": "string", "description": "The Stock Keeping Unit (SKU) identifier."}
                },
                "required": ["sku"]
            }
        ),
        types.Tool(
            name="track_shipment",
            description="Returns status, current location, and ETA for a shipment.",
            inputSchema={
                "type": "object",
                "properties": {
                    "shipment_id": {"type": "string", "description": "The unique identifier for the shipment."}
                },
                "required": ["shipment_id"]
            }
        )
    ]

# 2. Define Tool Execution
@server.call_tool()
async def handle_call_tool(name: str, arguments: dict | None) -> list[types.TextContent]:
    if name == "get_inventory":
        sku = (arguments or {}).get("sku", "").upper()
        inventory_data = {
            "SKU-123": {"quantity": 500, "location": "Warehouse A", "status": "In Stock"},
            "SKU-456": {"quantity": 0, "location": "Warehouse B", "status": "Out of Stock"},
            "SKU-789": {"quantity": 150, "location": "Warehouse A", "status": "Low Stock"},
        }
        data = inventory_data.get(sku)
        if data:
            return [types.TextContent(type="text", text=f"SKU: {sku}, Quantity: {data['quantity']}, Location: {data['location']}, Status: {data['status']}")]
        return [types.TextContent(type="text", text=f"Inventory data for SKU {sku} not found.")]

    elif name == "track_shipment":
        shipment_id = (arguments or {}).get("shipment_id", "").upper()
        shipment_data = {
            "SHP-987": {"status": "In Transit", "location": "Oakland, CA", "eta": "2026-05-06"},
            "SHP-654": {"status": "Delivered", "location": "New York, NY", "eta": "2026-05-01"},
            "SHP-321": {"status": "Processing", "location": "Los Angeles, CA", "eta": "2026-05-10"},
        }
        data = shipment_data.get(shipment_id)
        if data:
            return [types.TextContent(type="text", text=f"Shipment ID: {shipment_id}, Status: {data['status']}, Current Location: {data['location']}, ETA: {data['eta']}")]
        return [types.TextContent(type="text", text=f"Shipment tracking for ID {shipment_id} not found.")]

    raise ValueError(f"Unknown tool: {name}")

# 3. Streamable HTTP Layer using Flask
app = Flask(__name__)

@app.route("/", methods=["POST"])
def mcp_endpoint():
    try:
        request_data = request.get_json(force=True)
        method = request_data.get("method")
        params = request_data.get("params", {})
        request_id = request_data.get("id")

        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)

        if method == "tools/list":
            result = loop.run_until_complete(handle_list_tools())
            # Convert types.Tool objects to dicts
            tools = [t.model_dump() if hasattr(t, "model_dump") else t for t in result]
            response = {
                "jsonrpc": "2.0",
                "id": request_id,
                "result": {"tools": tools}
            }
        elif method == "tools/call":
            tool_name = params.get("name")
            tool_args = params.get("arguments")
            result = loop.run_until_complete(handle_call_tool(tool_name, tool_args))
            # Convert types.TextContent objects to dicts
            content = [c.model_dump() if hasattr(c, "model_dump") else c for c in result]
            response = {
                "jsonrpc": "2.0",
                "id": request_id,
                "result": {"content": content}
            }
        elif method == "initialize":
            response = {
                "jsonrpc": "2.0",
                "id": request_id,
                "result": {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {"tools": {}},
                    "serverInfo": {"name": "supply-chain-mcp", "version": "0.1.0"}
                }
            }
        else:
            # Fallback for other methods
            response = {
                "jsonrpc": "2.0",
                "id": request_id,
                "error": {"code": -32601, "message": f"Method {method} not found"}
            }

        loop.close()
        return jsonify(response)
    except Exception as e:
        logger.error(f"Error executing JSON-RPC request: {e!s}")
        return jsonify({"jsonrpc": "2.0", "error": {"code": -32603, "message": str(e)}, "id": None}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
