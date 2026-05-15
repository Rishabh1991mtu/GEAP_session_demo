def verify_eligibility(customer_id: str, serial_number: str) -> str:
    """Verifies if the customer and product are eligible for a warranty claim.
    
    Args:
        customer_id: The unique identifier for the customer.
        serial_number: The serial number of the product.
    
    Returns:
        A string indicating eligibility status and warranty details.
    """
    # Mock CRM data
    eligible_products = {
        "SN-100": {"customer_id": "C-123", "status": "Active", "expiry": "2027-01-01", "type": "Platinum"},
        "SN-200": {"customer_id": "C-456", "status": "Expired", "expiry": "2025-01-01", "type": "Basic"},
    }
    
    product = eligible_products.get(serial_number.upper())
    if not product:
        return f"Error: Serial number {serial_number} not found in our records."
    
    if product["customer_id"] != customer_id.upper():
        return f"Error: Customer ID {customer_id} does not match the registered owner for this product."
    
    if product["status"] == "Expired":
        return f"Ineligible: Warranty for product {serial_number} expired on {product['expiry']}."
    
    return f"Eligible: {product['type']} warranty is active until {product['expiry']}."


def check_parts_availability(part_number: str) -> str:
    """Checks stock levels and coverage for a specific part.
    
    Args:
        part_number: The identifier for the part.
        
    Returns:
        A string with stock level and warranty coverage information.
    """
    # Mock ERP data
    parts_data = {
        "PART-001": {"name": "Compressor", "stock": 15, "covered": True},
        "PART-002": {"name": "Control Board", "stock": 0, "covered": True},
        "PART-003": {"name": "External Casing", "stock": 50, "covered": False},
    }
    
    part = parts_data.get(part_number.upper())
    if not part:
        return f"Error: Part number {part_number} not found in catalog."
    
    coverage = "Covered under standard warranty." if part["covered"] else "NOT covered under warranty (Wear & Tear)."
    stock = f"{part['stock']} units in stock." if part["stock"] > 0 else "Currently out of stock."
    
    return f"Part: {part['name']}, Stock: {stock} Status: {coverage}"


def lookup_part_from_description(failure_description: str) -> str:
    """Suggests a part number based on the failure description.
    
    Args:
        failure_description: A description of the problem.
        
    Returns:
        The suggested part number and name.
    """
    description_map = {
        "not cooling": "PART-001 (Compressor)",
        "won't turn on": "PART-002 (Control Board)",
        "dent": "PART-003 (External Casing)",
    }
    
    for key, value in description_map.items():
        if key in failure_description.lower():
            return f"Suggested Part: {value}"
    
    return "Error: Could not identify part from description. Please consult the manual."
