# 0 to 30.0848 mm/day: one irrigation engine, four parameter sets, a cliff

> [English](#english) | [简体中文](#简体中文) · [https://www.supercalculator.top/insights/ag-02-threshold-irrigation-net-water-demand-case-23](https://www.supercalculator.top/insights/ag-02-threshold-irrigation-net-water-demand-case-23)

## English

**Change only et0 and kc, and net irrigation demand jumps from being wiped out by effective rainfall to a 30.0848 mm/day boundary breach.**

> **Key takeaway**: The safe band is clamped to 0, the critical band fires threshold index 2, and the BLOCK edge hits 30.0848 mm/day — 6.1× the warning band.

## Four parameter sets, one cliff from 0 to 30.0848 mm/day

Run the same [Irrigation & Crop Water — Case 23](https://www.supercalculator.top/calc/ag-02-023--ag-1140) engine and change only two inputs — reference evapotranspiration (et0) and crop coefficient (kc) — and net irrigation demand i_net jumps from **0 mm/day** to **30.0848 mm/day**. This is not model drift; it is the real edge of a threshold ladder.

| Band | et0 (mm/day) | kc | p_eff (mm/day) | i_net (mm/day) | Status |
|---|---|---|---|---|---|
| safe | 2.4 | 0.545 | 3 | 0 | safe |
| warning | 8.4 | 0.944 | 3 | 4.9296 | safe |
| critical | 15 | 1.382 | 3 | 17.73 | critical |
| BLOCK edge | 19.6 | 1.688 | 3 | 30.0848 | critical |

### Key findings

1. **Effective rainfall wipes out ET**: in the safe band, et0×kc = 1.308 mm/day, below p_eff = 3 mm/day, so net demand is clamped to 0.
2. **Warning band stays safe**: i_net = 4.9296 mm/day still returns a safe status — the threshold has not been breached.
3. **Critical band fires first**: i_net = 17.73 mm/day triggers threshold index 2.
4. **BLOCK edge doubles down**: i_net = 30.0848 mm/day is 6.1× the warning band.

> ⚠️ **Extreme-condition boundary reference**: et0 = 19.6 mm/day and kc = 1.688 exceed the common FAO-56 crop-coefficient range (most crops kc ≤ 1.2). Treat this set as a stress-test boundary, not a production irrigation recommendation.

### How to use it

Open [Irrigation & Crop Water — Case 23](https://www.supercalculator.top/calc/ag-02-023--ag-1140), enter your site's et0 and crop kc, and get today's net irrigation demand. For pond or aquaculture water budgets, pair it with [Stocking Density](https://www.supercalculator.top/calc/stocking-density--ag-015).

## FAQ

### Why is net irrigation demand 0 in the safe band?

Because et0 × kc = 2.4 × 0.545 = 1.308 mm/day, below effective rainfall p_eff = 3 mm/day, so ET demand is fully covered and net demand is clamped to 0.

### What triggers the critical band?

At et0 = 15 mm/day and kc = 1.382, i_net = 17.73 mm/day, firing threshold index 2 and flipping status from safe to critical.

### Can the 30.0848 mm/day BLOCK edge be used for production decisions?

No. et0 = 19.6 mm/day and kc = 1.688 are extreme-condition boundary references, outside the common FAO-56 crop-coefficient range, and are meant for stress testing only.

### What standard does this engine follow?

It follows AUTH-AG-FAO56, computing net irrigation demand as i_net = max(0, et0 × kc − p_eff).

---

## 简体中文

**只改 et0 与 kc 两个输入，净灌溉需水量从被有效降水清零，一路冲到 30.0848 mm/day 的越界边界。**

> **核心结论**：safe 区净需水量被截断为 0，critical 区首次触发阈值索引 2，越界边界达 30.0848 mm/day——是临界区的 6.1 倍。

## 4 组参数，一条从 0 到 30.0848 mm/day 的断崖

同一套 [水稻田 · 净灌溉需水量](https://www.supercalculator.top/zh-cn/calc/ag-02-023--ag-1140) 算子，只改两个输入——参考蒸散量 et0 与作物系数 kc——净灌溉需水量 i_net 就从 **0 mm/day** 一路冲到 **30.0848 mm/day**。这不是模型漂移，而是阈值分档的真实边界。

| 分档 | et0 (mm/day) | kc | p_eff (mm/day) | i_net (mm/day) | 状态 |
|---|---|---|---|---|---|
| safe 安全区 | 2.4 | 0.545 | 3 | 0 | safe |
| warning 临界区 | 8.4 | 0.944 | 3 | 4.9296 | safe |
| critical 超限区 | 15 | 1.382 | 3 | 17.73 | critical |
| 越界 BLOCK 边界 | 19.6 | 1.688 | 3 | 30.0848 | critical |

### 关键发现

1. **有效降水吃掉全部蒸散**：safe 区 et0×kc = 1.308 mm/day，低于 p_eff = 3 mm/day，净需水量被截断为 0。
2. **临界区仍在安全侧**：warning 区 i_net = 4.9296 mm/day，状态仍为 safe，阈值尚未被击穿。
3. **超限区首次触发 critical**：critical 区 i_net = 17.73 mm/day，触发阈值索引 2。
4. **越界边界翻倍**：BLOCK 边界 i_net = 30.0848 mm/day，是临界区的 6.1 倍。

> ⚠️ **极端工况边界参考**：et0 = 19.6 mm/day 与 kc = 1.688 已超出 FAO-56 常见作物系数区间（多数作物 kc ≤ 1.2），该组数据仅作边界压力测试参考，不宜直接用于生产灌溉决策。

### 怎么用

打开 [水稻田 · 净灌溉需水量](https://www.supercalculator.top/zh-cn/calc/ag-02-023--ag-1140)，输入你所在站点的 et0 与作物 kc，即可得到当日净灌溉需水量。若同时管理养殖水体，可配合 [养殖密度与水体载鱼量](https://www.supercalculator.top/zh-cn/calc/stocking-density--ag-015) 做水肥一体化核算。

## 常见问题

### 为什么 safe 安全区的净灌溉需水量是 0？

因为 et0 × kc = 2.4 × 0.545 = 1.308 mm/day，低于有效降水 p_eff = 3 mm/day，蒸散需求被降水完全覆盖，净需水量被截断为 0。

### critical 超限区在什么条件下触发？

当 et0 = 15 mm/day、kc = 1.382 时，i_net = 17.73 mm/day，触发阈值索引 2，状态由 safe 变为 critical。

### 越界 BLOCK 边界的 30.0848 mm/day 能直接用于生产决策吗？

不能。et0 = 19.6 mm/day 与 kc = 1.688 属于极端工况边界参考，超出 FAO-56 常见作物系数区间，仅用于压力测试。

### 这个算子遵循什么标准？

遵循 AUTH-AG-FAO56 标准，基于参考蒸散量 et0 与作物系数 kc 计算净灌溉需水量 i_net = max(0, et0 × kc − p_eff)。

---

Full report / 完整报告: [https://www.supercalculator.top/insights/ag-02-threshold-irrigation-net-water-demand-case-23](https://www.supercalculator.top/insights/ag-02-threshold-irrigation-net-water-demand-case-23)
