"""
Amazon FBA Restock Calculator
Intelligent restock recommendations with timeline visualization
"""

from typing import Dict, List, Literal
from datetime import datetime, timedelta
try:
    from .strategies import calculate_strategies, ShippingMethod
except ImportError:
    from strategies import calculate_strategies, ShippingMethod

StrategyType = Literal["economic", "balanced", "safe"]


def calculate_restock(
    daily_sales: float,
    domestic_days: int = 7,
    shipping_days: int = 40,
    safety_days: int = 14,
    restock_frequency: int = 30,
    current_stock: int = 0,
    sales_history: List[float] = None
) -> Dict:
    """
    Calculate restock recommendations with full breakdown

    Args:
        daily_sales: Average daily sales (units)
        domestic_days: Domestic preparation time (days)
        shipping_days: Shipping time to FBA (days)
        safety_days: Safety stock buffer (days)
        restock_frequency: How often to restock (days)
        current_stock: Current inventory level
        sales_history: List of daily sales for stability analysis

    Returns:
        Dictionary with complete calculation breakdown
    """

    # Step 1: Calculate total lead time
    total_lead_time = domestic_days + shipping_days + safety_days

    # Step 2: Analyze sales stability
    stability = analyze_sales_stability(daily_sales, sales_history)

    # Step 3: Calculate safety stock
    stability_factor = get_stability_factor(stability)
    safety_stock = daily_sales * safety_days * stability_factor

    # Step 4: Calculate order quantity
    base_quantity = daily_sales * restock_frequency
    recommended_quantity = base_quantity + safety_stock

    # Step 5: Calculate reorder point
    reorder_point = daily_sales * total_lead_time

    # Step 6: Generate strategies
    strategies = calculate_strategies(
        daily_sales=daily_sales,
        domestic_days=domestic_days,
        safety_days=safety_days,
        restock_frequency=restock_frequency,
        stability_factor=stability_factor
    )

    # Step 7: Select best strategy
    recommended_strategy = select_best_strategy(strategies, stability)

    # Step 8: Calculate timeline
    timeline = generate_timeline(domestic_days, shipping_days)

    # Step 9: Generate warnings
    warnings = generate_warnings(
        current_stock, reorder_point, daily_sales, total_lead_time
    )

    return {
        "input": {
            "daily_sales": daily_sales,
            "domestic_days": domestic_days,
            "shipping_days": shipping_days,
            "safety_days": safety_days,
            "restock_frequency": restock_frequency,
            "current_stock": current_stock
        },
        "lead_time": {
            "domestic": domestic_days,
            "shipping": shipping_days,
            "safety": safety_days,
            "total": total_lead_time
        },
        "stability_analysis": stability,
        "calculation": {
            "base_quantity": round(base_quantity),
            "safety_stock": round(safety_stock),
            "recommended_quantity": round(recommended_quantity),
            "reorder_point": round(reorder_point)
        },
        "strategies": strategies,
        "recommended_strategy": recommended_strategy,
        "timeline": timeline,
        "next_restock_date": (datetime.now() + timedelta(days=calculate_days_until_restock(
            current_stock, daily_sales, reorder_point
        ))).strftime("%Y-%m-%d"),
        "warnings": warnings
    }


def analyze_sales_stability(daily_sales: float, sales_history: List[float] = None) -> Dict:
    """
    Analyze sales stability based on historical data or default assumptions
    """
    if not sales_history or len(sales_history) < 7:
        # Default assumption for new products
        return {
            "level": "fluctuating",
            "cv": 0.25,
            "description": "销售波动 (默认新货品)",
            "confidence": "medium"
        }

    # Calculate coefficient of variation
    mean_sales = sum(sales_history) / len(sales_history)
    variance = sum((x - mean_sales) ** 2 for x in sales_history) / len(sales_history)
    std_dev = variance ** 0.5
    cv = std_dev / mean_sales if mean_sales > 0 else 0

    if cv < 0.2:
        level = "stable"
        description = "销售稳定"
    elif cv < 0.4:
        level = "fluctuating"
        description = "销售波动"
    else:
        level = "unstable"
        description = "销售不稳定"

    return {
        "level": level,
        "cv": round(cv, 2),
        "description": description,
        "confidence": "high" if len(sales_history) >= 30 else "medium"
    }


def get_stability_factor(stability: Dict) -> float:
    """Get safety factor based on stability level"""
    factors = {
        "stable": 1.0,
        "fluctuating": 1.3,
        "unstable": 1.6
    }
    return factors.get(stability["level"], 1.3)


def select_best_strategy(strategies: Dict, stability: Dict) -> str:
    """Select best strategy based on sales stability"""
    level = stability["level"]
    if level == "stable":
        return "economic"
    elif level == "unstable":
        return "safe"
    else:
        return "balanced"


def generate_timeline(domestic_days: int, shipping_days: int) -> List[Dict]:
    """Generate visual timeline of restock process"""
    timeline = []
    current_date = datetime.now()

    # Domestic preparation
    timeline.append({
        "phase": "国内备货",
        "days": domestic_days,
        "start": current_date.strftime("%m-%d"),
        "end": (current_date + timedelta(days=domestic_days)).strftime("%m-%d"),
        "icon": "📦"
    })
    current_date += timedelta(days=domestic_days)

    # Shipping
    timeline.append({
        "phase": "国际运输",
        "days": shipping_days,
        "start": current_date.strftime("%m-%d"),
        "end": (current_date + timedelta(days=shipping_days)).strftime("%m-%d"),
        "icon": "🚢"
    })
    current_date += timedelta(days=shipping_days)

    # FBA receiving
    timeline.append({
        "phase": "FBA入仓",
        "days": 3,
        "start": current_date.strftime("%m-%d"),
        "end": (current_date + timedelta(days=3)).strftime("%m-%d"),
        "icon": "📋"
    })

    return timeline


def calculate_days_until_restock(current_stock: int, daily_sales: float, reorder_point: float) -> int:
    """Calculate days until restock needed"""
    if daily_sales <= 0:
        return 999
    days = (current_stock - reorder_point) / daily_sales
    return max(0, int(days))


def generate_warnings(current_stock: int, reorder_point: float, daily_sales: float, total_lead_time: int) -> List[str]:
    """Generate risk warnings"""
    warnings = []

    if current_stock <= 0:
        warnings.append("🔴 当前库存为0 - 需要立即补货!")
    elif current_stock < reorder_point:
        days_until_stockout = current_stock / daily_sales if daily_sales > 0 else 0
        warnings.append(f"⚠️ 库存低于补货点 - 预计{days_until_stockout:.0f}天后断货")

    if total_lead_time > 60:
        warnings.append("⚠️ 总 lead time 超过60天 - 建议增加安全库存或选择更快运输方式")

    if daily_sales > 100:
        warnings.append("ℹ️ 销量较大 - 建议分批发货降低风险")

    return warnings


def format_output(result: Dict) -> str:
    """Format calculation result as readable output"""
    inp = result["input"]
    lt = result["lead_time"]
    calc = result["calculation"]
    stab = result["stability_analysis"]

    output = f"""
📦 Amazon FBA 智能补货计算
================================
输入: 日销{inp['daily_sales']:.0f}, 备货{inp['domestic_days']}天, 运输{inp['shipping_days']}天, 安全{inp['safety_days']}天

⏱️ 时间线: {lt['domestic']} + {lt['shipping']} + {lt['safety']} = {lt['total']}天 总周期

📊 销售稳定性: {stab['description']} (CV={stab['cv']})

🧮 计算结果:
├─ 基础补货量: {calc['base_quantity']} units ({inp['restock_frequency']}天销量)
├─ 安全库存:   {calc['safety_stock']} units ({inp['safety_days']}天 × 系数{get_stability_factor(stab):.1f})
├─ 建议补货量: {calc['recommended_quantity']} units
└─ 补货触发点: {calc['reorder_point']} units (库存低于此值立即补货)

📋 三种策略对比:
"""

    for name, strategy in result["strategies"].items():
        method_name = {"sea": "海运", "standard": "空运", "express": "快递"}.get(strategy["method"], strategy["method"])
        output += f"├─ {strategy['name']}: {method_name}{strategy['shipping_days']}天, 订{strategy['quantity']}件, 运费¥{strategy['shipping_cost']:.0f}\n"

    rec = result["recommended_strategy"]
    output += f"\n🎯 推荐策略: {result['strategies'][rec]['name']}"
    output += f"\n📅 建议下次补货: {result['next_restock_date']}"

    if result["warnings"]:
        output += "\n\n⚠️ 风险提示:\n"
        for warning in result["warnings"]:
            output += f"  {warning}\n"

    output += "\n✅ 计算完成"
    return output
