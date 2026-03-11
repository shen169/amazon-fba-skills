"""
Currency exchange rate service
Note: In production, use real-time API. Here using approximate rates.
"""

# Approximate rates (CNY to target currency)
RATES = {
    "USD": 0.138,   # 1 CNY = 0.138 USD
    "CAD": 0.186,   # 1 CNY = 0.186 CAD
    "EUR": 0.128,   # 1 CNY = 0.128 EUR
    "GBP": 0.109,   # 1 CNY = 0.109 GBP
    "JPY": 20.5,    # 1 CNY = 20.5 JPY
}

def convert_cny_to_currency(amount_cny: float, currency: str) -> float:
    """
    Convert CNY amount to target currency

    Args:
        amount_cny: Amount in Chinese Yuan
        currency: Target currency code

    Returns:
        Converted amount
    """
    rate = RATES.get(currency, 0.138)  # Default to USD
    return amount_cny * rate

def get_exchange_rate(currency: str) -> float:
    """Get exchange rate for currency"""
    return RATES.get(currency, 0.138)

def get_currency_symbol(currency: str) -> str:
    """Get currency symbol"""
    symbols = {
        "USD": "$",
        "CAD": "C$",
        "EUR": "€",
        "GBP": "£",
        "JPY": "¥"
    }
    return symbols.get(currency, "$")

def format_rate_display(currency: str) -> str:
    """Format exchange rate for display"""
    rate = get_exchange_rate(currency)
    return f"1 CNY = {rate:.4f} {currency}"