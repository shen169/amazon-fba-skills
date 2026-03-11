"""
Shipping cost calculator from China to Amazon FBA
"""

def calculate_shipping_cost(weight_kg: float, method: str = "standard") -> float:
    """
    Calculate shipping cost from China to Amazon warehouse

    Args:
        weight_kg: Chargeable weight in kg
        method: "express" (快递), "standard" (标准), or "sea" (海运)

    Returns:
        Cost in CNY
    """
    rates = {
        "express": 35,    # DHL/FedEx/UPS
        "standard": 18,   # Air freight + local delivery
        "sea": 12         # Sea freight (slowest, cheapest)
    }

    rate = rates.get(method, 18)
    return weight_kg * rate

def get_shipping_options(weight_kg: float) -> dict:
    """Get all shipping options with costs and transit times"""
    return {
        "express": {
            "cost": weight_kg * 35,
            "time": "3-5 days",
            "method": "DHL/FedEx/UPS"
        },
        "standard": {
            "cost": weight_kg * 18,
            "time": "10-15 days",
            "method": "Air freight"
        },
        "sea": {
            "cost": weight_kg * 12,
            "time": "30-40 days",
            "method": "Sea freight"
        }
    }