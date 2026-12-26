[English](README.md) | **简体中文** | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 0 到 30.0848 mm/day：同一套水稻田灌溉算子，4 组参数跑出断崖式反差

[![Domain](https://img.shields.io/badge/domain-Agriculture-%26-Food-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-AG-02-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 可通过上方三个已注册 DOI 引用或下载本仓库。

**只改 et0 与 kc 两个输入，净灌溉需水量从被有效降水清零，一路冲到 30.0848 mm/day 的越界边界。**

| 项目 | 值 |
| --- | --- |
| 内容类型 | `data_trend_report` (trend) |
| 所属领域 | Agriculture & Food / 农业与食品 (`AG`) |
| 二级子类 | Irrigation & Crop Water / 灌溉与需水 (`AG-02`) |
| 关联算子 | 2 |
| 文章 ID | `TRD-00046` |
| 许可证 | MIT © TRANSCEND DATA LLC |

## 核心结论

> safe 区净需水量被截断为 0，critical 区首次触发阈值索引 2，越界边界达 30.0848 mm/day——是临界区的 6.1 倍。

### 完整报告中的高频问题

- **为什么 safe 安全区的净灌溉需水量是 0？**
- **critical 超限区在什么条件下触发？**
- **越界 BLOCK 边界的 30.0848 mm/day 能直接用于生产决策吗？**
- **这个算子遵循什么标准？**

## 公式与参数对照表

### 输入参数

| 算子 | 入参键 | 类型 | 默认值 | 单位 | 允许单位 |
| --- | --- | --- | ---: | --- | --- |
| `ag-02-023--ag-1140` | `et0` | number | 5 | mm/day | mm/day, mm/month, in/day |
| `ag-02-023--ag-1140` | `kc` | number | 1.2 | empty | empty |
| `ag-02-023--ag-1140` | `p_eff` | number | 3 | mm/day | mm/day, mm/month, in/day |
| `stocking-density--ag-015` | `area` | number | 1000 | m2 | m2, mu, ha, ft2 |
| `stocking-density--ag-015` | `volume` | number | 1500 | m3 | m3, L, gal |
| `stocking-density--ag-015` | `fish_count` | number | 15000 | empty | empty |
| `stocking-density--ag-015` | `avg_weight` | number | 250 | g | g, kg |
| `stocking-density--ag-015` | `survival_rate` | number | 90 | % | % |
| `stocking-density--ag-015` | `system_type` | select | pond | empty | empty |
| `stocking-density--ag-015` | `do_supply` | number | 0 | kg/d | kg/d, g/d |
| `stocking-density--ag-015` | `oxygen_consumption_rate` | number | 0 | kg/kg/d | kg/kg/d |

### 输出结果

| 算子 | 出参键 | 单位 | 精度 | 主输出 |
| --- | --- | --- | ---: | :---: |
| `ag-02-023--ag-1140` | `et_c` | mm/day | 3 |  |
| `ag-02-023--ag-1140` | `i_net` | mm/day | 3 | ✓ |
| `stocking-density--ag-015` | `area_density` | 尾/m² | 2 | ✓ |
| `stocking-density--ag-015` | `biomass_density` | kg/m³ | 3 | ✓ |
| `stocking-density--ag-015` | `effective_count` | 尾 | 0 |  |
| `stocking-density--ag-015` | `total_biomass_kg` | kg | 2 |  |
| `stocking-density--ag-015` | `max_carrying_capacity` | kg | 2 |  |
| `stocking-density--ag-015` | `area_density_ratio` | - | 3 |  |
| `stocking-density--ag-015` | `biomass_density_ratio` | - | 3 |  |

### 核心公式（摘自 src/ 分步计算）

| 算子 | 公式 |
| --- | --- |
| `ag-02-023--ag-1140` | — |
| `stocking-density--ag-015` | — |

## 关联算子列表

下列算子均在 `src/` 中提供真实、零外部依赖的实现。

- **[水稻田 · 净灌溉需水量计算器](https://www.supercalculator.top/zh-cn/calc/ag-02-023--ag-1140)** — `AG-1140` / `ag-02-023--ag-1140`
  - 输入参数: et0 (mm/day), kc (empty), p_eff (mm/day)
  - 输出结果: et_c (mm/day), i_net (mm/day)
  - 标准依据: `AUTH-AG-FAO56` · 源码: `src/ag-02-023--ag-1140.js`, `src/ag-02-023--ag-1140.py`
- **[养殖密度与水体载鱼量计算器](https://www.supercalculator.top/zh-cn/calc/stocking-density--ag-015)** — `AG-015` / `stocking-density--ag-015`
  - 输入参数: area (m2), volume (m3), fish_count (empty), avg_weight (g), survival_rate (%), system_type (empty), do_supply (kg/d), oxygen_consumption_rate (kg/kg/d)
  - 输出结果: area_density (尾/m²), biomass_density (kg/m³), effective_count (尾), total_biomass_kg (kg), max_carrying_capacity (kg), area_density_ratio (-), biomass_density_ratio (-)
  - 标准依据: `REF-AG-LEGACY` · 源码: `src/stocking-density--ag-015.js`, `src/stocking-density--ag-015.py`

## 仓库结构

```text
0-to-30-0848-mm-day-one-irrigation-engine-four-parameter-sets-a-cliff/
├── README.md · README.zh-CN.md · README.zh-TW.md
├── README.ja.md · README.fr.md · README.es.md
├── insights.md
├── SKILL.md
├── mcp-config.json
├── preview.html
├── package.json
├── LICENSE
├── src/   (one .js + .py per calculator, plus run_all.js)
├── data/  (sample_cases.json, chart_data.json)
└── assets/ (optional cover.webp)
```

## 完整报告

- 完整报告 (数据对比报告): [https://www.supercalculator.top/zh-cn/insights/ag-02-threshold-irrigation-net-water-demand-case-23](https://www.supercalculator.top/zh-cn/insights/ag-02-threshold-irrigation-net-water-demand-case-23)

## 快速运行

```bash
# 用 sample_cases 串联运行全部算子
node src/run_all.js

# 单个算子（Node，CommonJS）
node -e 'const {calculate}=require("./src/ag-02-023--ag-1140.js"); console.log(calculate({"et0":5,"kc":1.2,"p_eff":3}, {"et0":"mm/day","kc":"empty","p_eff":"mm/day"}));'

# 单个算子（Python）
python -c "import runpy; m=runpy.run_path('src/ag-02-023--ag-1140.py'); print(m['calculate']({'et0': 5, 'kc': 1.2, 'p_eff': 3}, {'et0': 'mm/day', 'kc': 'empty', 'p_eff': 'mm/day'}))"
```

## 引用与 DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## 许可证

MIT © TRANSCEND DATA LLC. 详见 LICENSE。
