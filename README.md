# Claude Amazon FBA Skills

亚马逊FBA运营专用的 Claude Skills 集合，包含利润计算和补货计算两个核心工具。

## Skills 列表

### 1. amazon-profit-skill

亚马逊FBA利润计算器，支持完整的成本结构分析。

**功能：**
- 体积重量计算 (长×宽×高/5000)
- 中国到FBA运费计算 (快递/空运/海运)
- 2026年FBA费用计算 (按尺寸分级)
- 汇率转换 (CNY → USD/CAD/EUR/GBP/JPY)
- 15%推荐费计算
- 完整利润分析 (净利润/利润率/ROI/盈亏平衡点)

**用法：**
```
/amazon-profit price=29.99 currency=USD cost_cny=45 length=20 width=15 height=5 weight=0.5
```

**核心文件：**
- `scripts/calculator.py` - 主计算逻辑
- `scripts/fba_fees.py` - 2026 FBA费率表
- `scripts/shipping.py` - 运费计算
- `scripts/exchange_rate.py` - 汇率转换

---

### 2. amazon-restock-skill

智能补货计算器，提供三种策略对比和时间线可视化。

**功能：**
- Lead Time 计算 (备货+运输+安全库存)
- 销售稳定性分析 (稳定/波动/不稳定)
- 三种策略对比：
  - 经济型：海运40天，安全因子1.0
  - 平衡型：空运30天，安全因子1.3
  - 安全型：快递7天，安全因子1.6
- 补货触发点计算
- 时间线可视化
- 风险评估

**用法：**
```
/amazon-restock daily_sales=50 domestic_days=7 shipping_days=40 safety_days=15
```

**核心文件：**
- `scripts/restock_calc.py` - 补货计算逻辑
- `scripts/strategies.py` - 策略推荐
- `scripts/timeline.py` - 时间线可视化

---

## 安装使用

1. 克隆仓库到任意位置
2. 复制 skills 到 Claude Code 的 skills 目录：
   ```bash
   cp -r amazon-profit-skill amazon-restock-skill ~/.claude/skills/
   ```
3. 重启 Claude Code 即可使用 `/amazon-profit` 和 `/amazon-restock` 命令

## 费率参考

### 运费 (CNY/kg)
| 方式 | 价格 | 时效 |
|------|------|------|
| 快递 | ¥35 | 3-5天 |
| 空运 | ¥18 | 10-15天 |
| 海运 | ¥12 | 30-40天 |

### 汇率 (1 CNY)
- USD: 0.138
- CAD: 0.186
- EUR: 0.128
- GBP: 0.109
- JPY: 20.5

## License

MIT
