"""
Restock strategies with different shipping methods and risk profiles
"""

from typing import Dict, Literal
from dataclasses import dataclass

ShippingMethod = Literal["sea", "standard", "express"]


@dataclass
class ShippingConfig:
    name: str
    days: int
    cost_per_kg: float
    description: str


SHIPPING_METHODS = {
    "sea": ShippingConfig("海运", 40, 12, "经济型 - 成本低，适合稳定销售"),
    "standard": ShippingConfig("空运", 30, 18, "平衡型 - 速度适中"),
    "express": ShippingConfig("快递", 7, 35, "安全型 - 最快，适合紧急补货")
}


def calculate_strategies(
    daily_sales: float,
    domestic_days: int,
    safety_days: int,
    restock_frequency: int,
    stability_factor: float,
    unit_weight_kg: float = 0.5
) -> Dict:
    """
    Calculate three restock strategies

    Args:
        daily_sales: Average daily sales
        domestic_days: Domestic prep time
        safety_days: Safety buffer days
        restock_frequency: Restock cycle
        stability_factor: Risk adjustment factor
        unit_weight_kg: Average weight per unit

    Returns:
        Dictionary with three strategies (economic, balanced, safe)
    """
    strategies = {}

    # Strategy 1: Economic (Sea shipping)
    strategies["economic"] = calculate_single_strategy(
        name="经济型",
        method="sea",
        daily_sales=daily_sales,
        domestic_days=domestic_days,
        safety_days=safety_days,
        restock_frequency=restock_frequency,
        stability_factor=1.0,  # Lower safety for stable products
        unit_weight_kg=unit_weight_kg
    )

    # Strategy 2: Balanced (Standard air)
    strategies["balanced"] = calculate_single_strategy(
        name="平衡型",
        method="standard",
        daily_sales=daily_sales,
        domestic_days=domestic_days,
        safety_days=safety_days,
        restock_frequency=restock_frequency,
        stability_factor=stability_factor,
        unit_weight_kg=unit_weight_kg
    )

    # Strategy 3: Safe (Express)
    strategies["safe"] = calculate_single_strategy(
        name="安全型",
        method="express",
        daily_sales=daily_sales,
        domestic_days=domestic_days,
        safety_days=safety_days,
        restock_frequency=restock_frequency,
        stability_factor=1.6,  # Higher safety buffer
        unit_weight_kg=unit_weight_kg
    )

    return strategies


def calculate_single_strategy(
    name: str,
    method: ShippingMethod,
    daily_sales: float,
    domestic_days: int,
    safety_days: int,
    restock_frequency: int,
    stability_factor: float,
    unit_weight_kg: float
) -> Dict:
    """Calculate a single restock strategy"""

    config = SHIPPING_METHODS[method]

    # Calculate quantities
    base_quantity = daily_sales * restock_frequency
    safety_stock = daily_sales * safety_days * stability_factor
    total_quantity = base_quantity + safety_stock

    # Calculate total weight (assume 0.5kg per unit default)
    total_weight = total_quantity * unit_weight_kg

    # Calculate shipping cost
    shipping_cost = total_weight * config.cost_per_kg

    # Calculate total lead time
    total_lead_time = domestic_days + config.days + safety_days

    # Calculate risk score (lower is better)
    stockout_risk = calculate_stockout_risk(
        method, daily_sales, total_quantity, total_lead_time
    )

    return {
        "name": name,
        "method": method,
        "method_cn": config.name,
        "shipping_days": config.days,
        "description": config.description,
        "quantity": round(total_quantity),
        "base_quantity": round(base_quantity),
        "safety_stock": round(safety_stock),
        "total_weight_kg": round(total_weight, 1),
        "shipping_cost": round(shipping_cost, 2),
        "shipping_cost_per_kg": config.cost_per_kg,
        "total_lead_time": total_lead_time,
        "stockout_risk": stockout_risk,
        "stability_factor": stability_factor
    }


def calculate_stockout_risk(
    method: ShippingMethod,
    daily_sales: float,
    total_quantity: float,
    total_lead_time: int
) -> Dict:
    """
    Calculate stockout risk assessment
    """
    # Days of inventory coverage
    coverage_days = total_quantity / daily_sales if daily_sales > 0 else 999

    # Risk factors
    method_risk = {"sea": 0.4, "standard": 0.2, "express": 0.05}[method]
    lead_time_risk = min(total_lead_time / 100, 0.5)  # Cap at 0.5

    # Combined risk score (0-100, lower is better)
    risk_score = (method_risk * 40) + (lead_time_risk * 30) + max(0, (30 - coverage_days))
    risk_score = min(100, max(0, risk_score))

    if risk_score < 20:
        level = "低风险"
        color = "green"
    elif risk_score < 50:
        level = "中等风险"
        color = "yellow"
    else:
        level = "高风险"
        color = "red"

    return {
        "score": round(risk_score, 1),
        "level": level,
        "color": color,
        "coverage_days": round(coverage_days, 1)
    }


def get_strategy_recommendation(stability_level: str, urgency: str = "normal") -> str:
    """
    Get strategy recommendation based on situation

    Args:
        stability_level: "stable", "fluctuating", or "unstable"
        urgency: "low", "normal", or "high"

    Returns:
        Recommended strategy name
    """
    recommendations = {
        ("stable", "low"): "economic",
        ("stable", "normal"): "economic",
        ("stable", "high"): "balanced",
        ("fluctuating", "low"): "balanced",
        ("fluctuating", "normal"): "balanced",
        ("fluctuating", "high"): "safe",
        ("unstable", "low"): "balanced",
        ("unstable", "normal"): "safe",
        ("unstable", "high"): "safe"
    }

    return recommendations.get((stability_level, urgency), "balanced")
