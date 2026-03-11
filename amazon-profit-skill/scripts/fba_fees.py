"""
FBA Fulfillment Fee Calculator - 2026 Rates
Supports US, Canada, Europe, UK, Japan
"""

def to_inches(cm: float) -> float:
    """Convert cm to inches"""
    return cm / 2.54

def to_pounds(kg: float) -> float:
    """Convert kg to pounds"""
    return kg * 2.20462

def calculate_fba_fee(length_cm: float, width_cm: float, height_cm: float, weight_kg: float, currency: str) -> dict:
    """
    Calculate FBA fulfillment fee based on 2026 rates

    Returns:
        {"fee": float, "tier": str}
    """
    # Convert to imperial for US/Canada calculations
    l = to_inches(length_cm)
    w = to_inches(width_cm)
    h = to_inches(height_cm)
    weight_lb = to_pounds(weight_kg)

    girth = 2 * (w + h)
    length_plus_girth = l + girth

    # Determine size tier
    if l <= 15 and w <= 12 and h <= 0.75 and weight_lb <= 1:
        tier = "Small Standard"
        fee = calculate_us_small_standard(weight_lb)
    elif l <= 18 and w <= 14 and h <= 8 and weight_lb <= 20:
        tier = "Large Standard"
        fee = calculate_us_large_standard(weight_lb)
    elif l <= 60 and w <= 30 and length_plus_girth <= 130 and weight_lb <= 50:
        tier = "Small Oversize"
        fee = 6.78 + max(0, (weight_lb - 1)) * 0.38
    elif l <= 108 and length_plus_girth <= 165 and weight_lb <= 50:
        tier = "Large Oversize"
        fee = 8.58 + max(0, (weight_lb - 1)) * 0.38
    else:
        tier = "Extra Large"
        fee = 25.56 + max(0, (weight_lb - 1)) * 0.38

    # Convert to target currency
    if currency == "USD":
        return {"fee": round(fee, 2), "tier": tier}
    elif currency == "CAD":
        return {"fee": round(fee * 1.35, 2), "tier": tier}
    elif currency == "EUR":
        return {"fee": round(fee * 0.92, 2), "tier": tier}
    elif currency == "GBP":
        return {"fee": round(fee * 0.79, 2), "tier": tier}
    elif currency == "JPY":
        return {"fee": round(fee * 150), "tier": tier}
    else:
        return {"fee": round(fee, 2), "tier": tier}

def calculate_us_small_standard(weight_lb: float) -> float:
    """US Small Standard size rates 2026"""
    if weight_lb <= 0.125:
        return 3.32
    elif weight_lb <= 0.25:
        return 3.42
    elif weight_lb <= 0.375:
        return 3.45
    elif weight_lb <= 0.5:
        return 3.54
    elif weight_lb <= 0.625:
        return 3.68
    elif weight_lb <= 0.75:
        return 3.78
    elif weight_lb <= 0.875:
        return 3.91
    else:
        return 3.96

def calculate_us_large_standard(weight_lb: float) -> float:
    """US Large Standard size rates 2026"""
    if weight_lb <= 0.25:
        return 3.73
    elif weight_lb <= 0.5:
        return 3.95
    elif weight_lb <= 0.75:
        return 4.20
    elif weight_lb <= 1:
        return 4.60
    elif weight_lb <= 1.25:
        return 5.04
    elif weight_lb <= 1.5:
        return 5.42
    elif weight_lb <= 1.75:
        return 5.57
    elif weight_lb <= 2:
        return 5.82
    elif weight_lb <= 2.25:
        return 5.92
    elif weight_lb <= 2.5:
        return 6.10
    elif weight_lb <= 2.75:
        return 6.26
    elif weight_lb <= 3:
        return 6.67
    else:
        # Over 3 lb: $6.97 + $0.08 per 4 oz increment
        extra_oz = max(0, (weight_lb - 3) * 16)
        extra_fee = (extra_oz / 4) * 0.08
        return 6.97 + extra_fee