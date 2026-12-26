[English](README.md) | [简体中文](README.zh-CN.md) | **繁體中文** | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 0 到 30.0848 mm/day：同一套水稻田灌溉運算元，4 組引數跑出斷崖式反差

[![Domain](https://img.shields.io/badge/domain-Agriculture-%26-Food-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-AG-02-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 可透過上方三個已註冊 DOI 引用或下載本儲存庫。

**只改 et0 與 kc 兩個輸入，淨灌溉需水量從被有效降水清零，一路衝到 30.0848 mm/day 的越界邊界。**

| 項目 | 值 |
| --- | --- |
| 內容類型 | `data_trend_report` (trend) |
| 所屬領域 | Agriculture & Food / 农业与食品 (`AG`) |
| 二級子類 | Irrigation & Crop Water / 灌溉与需水 (`AG-02`) |
| 關聯算子 | 2 |
| 文章 ID | `TRD-00046` |
| 授權條款 | MIT © TRANSCEND DATA LLC |

## 核心結論

> safe 區淨需水量被截斷為 0，critical 區首次觸發閾值索引 2，越界邊界達 30.0848 mm/day——是臨界區的 6.1 倍。

### 完整報告中的高頻問題

- **為什麼 safe 安全區的淨灌溉需水量是 0？**
- **critical 超限區在什麼條件下觸發？**
- **越界 BLOCK 邊界的 30.0848 mm/day 能直接用於生產決策嗎？**
- **這個運算元遵循什麼標準？**

## 公式與參數對照表

### 輸入參數

| 算子 | 入參鍵 | 類型 | 預設值 | 單位 | 允許單位 |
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

### 輸出結果

| 算子 | 出參鍵 | 單位 | 精度 | 主輸出 |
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

### 核心公式（摘自 src/ 分步計算）

| 算子 | 公式 |
| --- | --- |
| `ag-02-023--ag-1140` | — |
| `stocking-density--ag-015` | — |

## 關聯算子清單

下列算子均在 `src/` 中提供真實、零外部依賴的實作。

- **[水稻田 · 淨灌溉需水量計算器](https://www.supercalculator.top/zh-tw/calc/ag-02-023--ag-1140)** — `AG-1140` / `ag-02-023--ag-1140`
  - 輸入參數: et0 (mm/day), kc (empty), p_eff (mm/day)
  - 輸出結果: et_c (mm/day), i_net (mm/day)
  - 標準依據: `AUTH-AG-FAO56` · 原始碼: `src/ag-02-023--ag-1140.js`, `src/ag-02-023--ag-1140.py`
- **[養殖密度與水體載魚量計算器](https://www.supercalculator.top/zh-tw/calc/stocking-density--ag-015)** — `AG-015` / `stocking-density--ag-015`
  - 輸入參數: area (m2), volume (m3), fish_count (empty), avg_weight (g), survival_rate (%), system_type (empty), do_supply (kg/d), oxygen_consumption_rate (kg/kg/d)
  - 輸出結果: area_density (尾/m²), biomass_density (kg/m³), effective_count (尾), total_biomass_kg (kg), max_carrying_capacity (kg), area_density_ratio (-), biomass_density_ratio (-)
  - 標準依據: `REF-AG-LEGACY` · 原始碼: `src/stocking-density--ag-015.js`, `src/stocking-density--ag-015.py`

## 儲存庫結構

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

## 完整報告

- 完整報告 (資料對比報告): [https://www.supercalculator.top/zh-tw/insights/ag-02-threshold-irrigation-net-water-demand-case-23](https://www.supercalculator.top/zh-tw/insights/ag-02-threshold-irrigation-net-water-demand-case-23)

## 快速執行

```bash
# 用 sample_cases 串聯執行全部算子
node src/run_all.js

# 單一算子（Node，CommonJS）
node -e 'const {calculate}=require("./src/ag-02-023--ag-1140.js"); console.log(calculate({"et0":5,"kc":1.2,"p_eff":3}, {"et0":"mm/day","kc":"empty","p_eff":"mm/day"}));'

# 單一算子（Python）
python -c "import runpy; m=runpy.run_path('src/ag-02-023--ag-1140.py'); print(m['calculate']({'et0': 5, 'kc': 1.2, 'p_eff': 3}, {'et0': 'mm/day', 'kc': 'empty', 'p_eff': 'mm/day'}))"
```

## 引用與 DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## 授權條款

MIT © TRANSCEND DATA LLC. 詳見 LICENSE。
