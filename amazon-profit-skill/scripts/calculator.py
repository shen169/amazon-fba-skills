"""
Amazon FBA Profit Calculator
Calculates complete cost structure with full transparency
"""

from typing import Dict, Literal
try:
    from .fba_fees import calculate_fba_fee
    from .shipping import calculate_shipping_cost
    from .exchange_rate import convert_cny_to_currency
except ImportError:
    from fba_fees import calculate_fba_fee
    from shipping import calculate_shipping_cost
    from exchange_rate import convert_cny_to_currency

Marketplace = Literal["USD", "CAD", "EUR", "GBP", "JPY"]


def calculate_profit(
    price: float,
    cost_cny: float,
    length: float,
    width: float,
    height: float,
    weight: float,
    currency: Marketplace = "USD",
    ad_spend: float = 0,
    shipping_method: str = "standard"
) -> Dict:
    """
    Calculate Amazon FBA profit with full breakdown

    Args:
        price: Selling price in marketplace currency
        cost_cny: Product cost in Chinese Yuan
        length, width, height: Dimensions in cm
        weight: Weight in kg
        currency: Marketplace currency code
        ad_spend: Advertising cost per unit
        shipping_method: "express", "standard", or "sea"

    Returns:
        Dictionary with complete calculation breakdown
    """

    # Step 1: Calculate dimensional weight
    volume_weight = (length * width * height) / 5000
    chargeable_weight = max(weight, volume_weight)

    # Step 2: Calculate shipping cost
    shipping_cost_cny = calculate_shipping_cost(chargeable_weight, shipping_method)
    shipping_cost = convert_cny_to_currency(shipping_cost_cny, currency)

    # Step 3: Calculate FBA fee
    fba_result = calculate_fba_fee(length, width, height, weight, currency)
    fba_fee = fba_result["fee"]
    size_tier = fba_result["tier"]

    # Step 4: Calculate referral fee (15% standard)
    referral_rate = 0.15
    referral_fee = price * referral_rate

    # Step 5: Convert product cost
    cost_converted = convert_cny_to_currency(cost_cny, currency)

    # Step 6: Calculate totals
    total_cost = shipping_cost + fba_fee + referral_fee + cost_converted + ad_spend
    profit = price - total_cost
    profit_margin = (profit / price * 100) if price > 0 else 0
    roi = (profit / total_cost * 100) if total_cost > 0 else 0
    break_even = total_cost

    return {
        "selling_price": price,
        "currency": currency,
        "cost_breakdown": {
            "product_cost": {
                "cny": cost_cny,
                "converted": round(cost_converted, 2),
                "currency": currency
            },
            "shipping": {
                "weight_kg": round(chargeable_weight, 2),
                "method": shipping_method,
                "cny": round(shipping_cost_cny, 2),
                "converted": round(shipping_cost, 2)
            },
            "fba_fee": {
                "amount": round(fba_fee, 2),
                "size_tier": size_tier
            },
            "referral_fee": {
                "amount": round(referral_fee, 2),
                "rate": "15%"
            },
            "ad_spend": ad_spend,
            "total_cost": round(total_cost, 2)
        },
        "profit_analysis": {
            "net_profit": round(profit, 2),
            "profit_margin": round(profit_margin, 1),
            "roi": round(roi, 1),
            "break_even_price": round(break_even, 2)
        },
        "warnings": generate_warnings(price, profit_margin)
    }


def generate_warnings(price: float, profit_margin: float) -> list:
    """Generate validation warnings"""
    warnings = []

    if price > 1000:
        warnings.append("⚠️ Price > $1000 - please verify input")

    if profit_margin > 80:
        warnings.append("⚠️ High profit margin (>80%) - verify cost inputs")
    elif profit_margin < 10 and profit_margin > 0:
        warnings.append("⚠️ Low profit margin (<10%) - consider price adjustment")
    elif profit_margin < 0:
        warnings.append("🔴 NEGATIVE PROFIT - check costs immediately!")

    return warnings


def format_output(result: Dict) -> str:
    """Format calculation result as readable output"""
    currency = result["currency"]
    symbol = {"USD": "$", "CAD": "C$", "EUR": "€", "GBP": "£", "JPY": "¥"}.get(currency, "$")

    cb = result["cost_breakdown"]
    pa = result["profit_analysis"]

    output = f"""
📊 Amazon FBA Profit Calculation
================================

💰 Selling Price: {symbol}{result['selling_price']:.2f} {currency}

📦 Cost Breakdown:
├─ Product Cost:      {symbol}{cb['product_cost']['converted']:.2f}  (¥{cb['product_cost']['cny']:.0f})
├─ Shipping to FBA:   {symbol}{cb['shipping']['converted']:.2f}  ({cb['shipping']['weight_kg']:.2f}kg @ {cb['shipping']['method']})
├─ FBA Fee:           {symbol}{cb['fba_fee']['amount']:.2f}  ({cb['fba_fee']['size_tier']})
├─ Referral Fee:      {symbol}{cb['referral_fee']['amount']:.2f}  ({cb['referral_fee']['rate']})
├─ Ad Spend:          {symbol}{cb['ad_spend']:.2f}
└─ Total Cost:        {symbol}{cb['total_cost']:.2f}

📈 Profit Analysis:
├─ Net Profit:        {symbol}{pa['net_profit']:.2f}
├─ Profit Margin:     {pa['profit_margin']:.1f}%
├─ ROI:               {pa['roi']:.1f}%
└─ Break-even Price:  {symbol}{pa['break_even_price']:.2f}
"""

    if result["warnings"]:
        output += "\n⚠️ Warnings:\n"
        for warning in result["warnings"]:
            output += f"  {warning}\n"

    output += "\n✅ Calculation complete. All fees based on 2026 rates."

    return output