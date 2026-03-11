# Amazon FBA Restock Formula Reference

## Core Formulas

### Total Lead Time
```
Total Lead Time = Domestic Days + Shipping Days + Safety Days
```

### Safety Stock
```
Safety Stock = Daily Sales × Safety Days × Stability Factor

Stability Factors:
- Stable sales: 1.0
- Fluctuating sales: 1.3
- Unstable sales: 1.6
```

### Order Quantity
```
Order Quantity = (Daily Sales × Restock Frequency) + Safety Stock
```

### Reorder Point
```
Reorder Point = Daily Sales × Total Lead Time
```

### Days of Inventory
```
Days of Inventory = Current Stock / Daily Sales
```

## Sales Stability Analysis

### Coefficient of Variation (CV)
```
CV = Standard Deviation / Mean

Interpretation:
- CV < 0.2: Stable
- CV 0.2-0.4: Fluctuating
- CV > 0.4: Unstable
```

## Shipping Methods

| Method | Days | Cost/kg | When to Use |
|--------|------|---------|-------------|
| Sea | 40 | ¥12 | Stable sales, cost-sensitive |
| Air Standard | 30 | ¥18 | Balanced approach |
| Express | 5-7 | ¥35 | Emergency, high-value items |

## Risk Indicators

### Stockout Risk Score
```
Risk Score = (Method Risk × 40) + (Lead Time Risk × 30) + Coverage Risk

Method Risk:
- Sea: 0.4
- Air Standard: 0.2
- Express: 0.05

Lead Time Risk = min(Total Lead Time / 100, 0.5)
Coverage Risk = max(0, 30 - Coverage Days)
```

### Buffer Recommendations
| Phase | Buffer Days |
|-------|-------------|
| Domestic Prep | +2 days |
| Export Customs | +1 day |
| International | +10% of shipping time |
| Import Customs | +2 days |
| FBA Receiving | +1 day |

## Decision Matrix

| Sales Pattern | Urgency | Recommended Strategy |
|---------------|---------|---------------------|
| Stable | Low | Economic (Sea) |
| Stable | Normal | Economic (Sea) |
| Stable | High | Balanced (Air) |
| Fluctuating | Low | Balanced (Air) |
| Fluctuating | Normal | Balanced (Air) |
| Fluctuating | High | Safe (Express) |
| Unstable | Low | Balanced (Air) |
| Unstable | Normal | Safe (Express) |
| Unstable | High | Safe (Express) |
