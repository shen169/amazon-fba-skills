"""
Timeline visualization for restock planning
"""

from typing import List, Dict
from datetime import datetime, timedelta


def generate_restock_timeline(
    domestic_days: int,
    shipping_days: int,
    fba_processing_days: int = 3,
    start_date: datetime = None
) -> List[Dict]:
    """
    Generate complete restock timeline

    Args:
        domestic_days: Days for domestic preparation
        shipping_days: Days for international shipping
        fba_processing_days: Days for FBA receiving
        start_date: Start date (default: today)

    Returns:
        List of timeline events
    """
    if start_date is None:
        start_date = datetime.now()

    timeline = []
    current_date = start_date

    # Phase 1: Domestic Preparation
    timeline.append({
        "phase": "国内备货",
        "phase_en": "Domestic Prep",
        "start_date": current_date,
        "end_date": current_date + timedelta(days=domestic_days),
        "duration_days": domestic_days,
        "description": "工厂生产、质检、国内物流",
        "icon": "🏭",
        "status": "pending"
    })
    current_date += timedelta(days=domestic_days)

    # Phase 2: Export Customs
    timeline.append({
        "phase": "出口报关",
        "phase_en": "Export Customs",
        "start_date": current_date,
        "end_date": current_date + timedelta(days=2),
        "duration_days": 2,
        "description": "报关、装柜、起运",
        "icon": "📋",
        "status": "pending"
    })
    current_date += timedelta(days=2)

    # Phase 3: International Shipping
    timeline.append({
        "phase": "国际运输",
        "phase_en": "Shipping",
        "start_date": current_date,
        "end_date": current_date + timedelta(days=shipping_days),
        "duration_days": shipping_days,
        "description": f"海运/空运至目的港 ({shipping_days}天)",
        "icon": "🚢" if shipping_days > 20 else "✈️",
        "status": "pending"
    })
    current_date += timedelta(days=shipping_days)

    # Phase 4: Import Customs
    timeline.append({
        "phase": "进口清关",
        "phase_en": "Import Customs",
        "start_date": current_date,
        "end_date": current_date + timedelta(days=3),
        "duration_days": 3,
        "description": "目的港清关、缴税",
        "icon": "🛃",
        "status": "pending"
    })
    current_date += timedelta(days=3)

    # Phase 5: FBA Receiving
    timeline.append({
        "phase": "FBA入仓",
        "phase_en": "FBA Receiving",
        "start_date": current_date,
        "end_date": current_date + timedelta(days=fba_processing_days),
        "duration_days": fba_processing_days,
        "description": "送货至FBA仓库、上架",
        "icon": "📦",
        "status": "pending"
    })

    return timeline


def format_timeline(timeline: List[Dict]) -> str:
    """Format timeline as visual string"""
    output = "\n📅 补货时间线:\n"
    output += "─" * 50 + "\n"

    total_days = sum(event["duration_days"] for event in timeline)

    for i, event in enumerate(timeline):
        start_str = event["start_date"].strftime("%m-%d")
        end_str = event["end_date"].strftime("%m-%d")

        # Visual bar representing duration
        bar_length = max(1, int(event["duration_days"] / total_days * 20))
        bar = "█" * bar_length

        output += f"{event['icon']} {event['phase']}: {start_str} → {end_str} ({event['duration_days']}天)\n"
        output += f"   {bar} {event['description']}\n"

        if i < len(timeline) - 1:
            output += "   ↓\n"

    return output


def calculate_critical_path(timeline: List[Dict]) -> Dict:
    """
    Calculate critical path and identify bottlenecks
    """
    total_days = sum(event["duration_days"] for event in timeline)

    # Find longest phase
    longest_phase = max(timeline, key=lambda x: x["duration_days"])

    # Calculate buffer time recommendations
    buffers = {
        "国内备货": 2,  # Add 2 days buffer for production delays
        "出口报关": 1,
        "国际运输": max(3, longest_phase["duration_days"] * 0.1),  # 10% buffer
        "进口清关": 2,
        "FBA入仓": 1
    }

    recommended_buffer = buffers.get(longest_phase["phase"], 2)

    return {
        "total_days": total_days,
        "longest_phase": longest_phase["phase"],
        "longest_duration": longest_phase["duration_days"],
        "bottleneck": longest_phase["phase"] if longest_phase["duration_days"] > 20 else None,
        "recommended_buffer_days": recommended_buffer,
        "safe_total_days": total_days + recommended_buffer
    }


def generate_gantt_chart(timeline: List[Dict], width: int = 40) -> str:
    """
    Generate ASCII Gantt chart
    """
    output = "\n📊 Gantt Chart:\n"
    output += "─" * (width + 20) + "\n"

    total_days = sum(event["duration_days"] for event in timeline)
    scale = width / total_days

    for event in timeline:
        start_pos = int((event["start_date"] - timeline[0]["start_date"]).days * scale)
        duration = int(event["duration_days"] * scale)
        duration = max(1, duration)

        line = f"{event['icon']} {event['phase'][:6]:6} │"
        line += " " * start_pos
        line += "█" * duration
        line += " " * (width - start_pos - duration)
        line += f"│ {event['duration_days']}天"

        output += line + "\n"

    return output


def get_inventory_projection(
    current_stock: int,
    daily_sales: float,
    inbound_quantity: int,
    timeline: List[Dict]
) -> List[Dict]:
    """
    Project inventory levels over time
    """
    projections = []
    stock = current_stock
    today = datetime.now()

    # Project until restock arrives
    total_lead_time = sum(event["duration_days"] for event in timeline)

    for day in range(0, total_lead_time + 15, 5):  # Every 5 days
        date = today + timedelta(days=day)
        projected_stock = max(0, stock - (daily_sales * day))

        # Add inbound stock when it arrives
        if day >= total_lead_time:
            projected_stock += inbound_quantity

        status = "正常"
        if projected_stock <= 0:
            status = "🔴 断货"
        elif projected_stock < daily_sales * 7:
            status = "⚠️ 低库存"

        projections.append({
            "date": date.strftime("%m-%d"),
            "days_from_now": day,
            "projected_stock": int(projected_stock),
            "status": status
        })

    return projections
