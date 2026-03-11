# Amazon Restock Calculator Skill

Calculate intelligent restock recommendations with timeline visualization for Amazon FBA sellers.

## Usage

```
/amazon-restock [daily_sales] [domestic_days] [shipping_days] [safety_days] [restock_frequency]
```

Or describe your situation:
- "Calculate restock for daily sales 50, domestic prep 5 days, sea shipping 40 days"
- "智能补货计算 日销30 海运40天 安全库存15天"

## Parameters

| Parameter | Description | Default |
|-----------|-------------|---------|
| daily_sales | Average daily sales (units) | required |
| domestic_days | Domestic preparation days | 7 |
| shipping_days | Shipping time to FBA | 40 (sea) |
| safety_days | Safety stock days | 14 |
| restock_frequency | How often to restock | 30 |

## Shipping Methods

| Method | Days | Cost/kg | Use Case |
|--------|------|---------|----------|
| Sea | 40 | ¥12 | Economic, stable sales |
| Standard | 30 | ¥18 | Balanced approach |
| Express | 5-7 | ¥35 | Emergency restock |

## Calculation Logic

### Total Lead Time
```
total_lead_time = domestic_days + shipping_days + safety_days
```

### Recommended Order Quantity
```
order_quantity = daily_sales × restock_frequency + safety_stock
safety_stock = daily_sales × safety_days × stability_factor
```

### Sales Stability Assessment
- **Stable** (CV < 0.2): safety_factor = 1.0
- **Fluctuating** (CV 0.2-0.4): safety_factor = 1.3
- **Unstable** (CV > 0.4): safety_factor = 1.6

### Restock Trigger Point
```
reorder_point = daily_sales × total_lead_time
```

### Strategies

| Strategy | Shipping | Safety Factor | Best For |
|----------|----------|---------------|----------|
| Economic | Sea (40d) | 1.0 | Stable sales, price-sensitive |
| Balanced | Standard (30d) | 1.3 | Moderate volatility |
| Safe | Express (7d) | 1.6 | Unstable sales, high value |

## Output Format

Displays:
- Total lead time calculation
- Three strategy recommendations (Economic/Balanced/Safe)
- Timeline visualization
- Risk warnings and suggestions
- Next restock date

## Example Output

```
📦 Amazon FBA Restock Calculation
=================================
Input: 日销50, 备货7天, 海运40天, 安全15天, 补货周期30天

⏱️ Timeline: 7 + 40 + 15 = 62 days total lead time

📊 Strategy Comparison:
├─ Economic (海运40天): Order 1650 units, Cost ¥19800
├─ Balanced (空运30天): Order 1950 units, Cost ¥35100
└─ Safe (快递7天): Order 2600 units, Cost ¥91000

🎯 Recommendation: Balanced strategy
⚠️ Warning: Current stock below safety threshold
```

## Files

- `scripts/restock_calc.py` - Restock calculation logic
- `scripts/timeline.py` - Timeline visualization
- `scripts/strategies.py` - Strategy recommendations
- `references/restock_formula.md` - Formula reference
