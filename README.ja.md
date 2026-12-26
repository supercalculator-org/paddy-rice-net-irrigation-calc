[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | **日本語** | [Français](README.fr.md) | [Español](README.es.md)

# 0 から 30.0848 mm/day：同じ水田灌漑エンジン、4 組のパラメータで断崖の落差

[![Domain](https://img.shields.io/badge/domain-Agriculture-%26-Food-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-AG-02-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 上記の 3 つの登録済み DOI から本リポジトリの引用・ダウンロードができます。

**et0 と kc の 2 入力だけを変えると、純灌漑需要水量は有効降雨でゼロに切り捨てられ、やがて 30.0848 mm/day の越界境界まで跳ね上がる。**

| 項目 | 値 |
| --- | --- |
| コンテンツ種別 | `data_trend_report` (trend) |
| 分野 | Agriculture & Food / 农业与食品 (`AG`) |
| サブカテゴリ | Irrigation & Crop Water / 灌溉与需水 (`AG-02`) |
| 関連計算ツール | 2 |
| 記事 ID | `TRD-00046` |
| ライセンス | MIT © TRANSCEND DATA LLC |

## 主な結論

> 安全帯は 0 に切り捨て、臨界帯は閾値インデックス 2 を発火、越界境界は 30.0848 mm/day で臨界帯の 6.1 倍。

### 本レポートで回答するよくある質問

- **安全帯で純灌漑需要水量が 0 になるのはなぜですか？**
- **臨界帯はどのような条件で発火しますか？**
- **越界 BLOCK 境界の 30.0848 mm/day は生産判断に使えますか？**
- **このエンジンはどの規格に準拠していますか？**

## 数式・パラメータ対応表

### 入力パラメータ

| 計算ツール | 入力キー | 型 | 既定値 | 単位 | 許容単位 |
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

### 出力結果

| 計算ツール | 出力キー | 単位 | 精度 | 主出力 |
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

### 主要数式（src/ の steps から抽出）

| 計算ツール | 数式 |
| --- | --- |
| `ag-02-023--ag-1140` | — |
| `stocking-density--ag-015` | — |

## 関連計算ツール一覧

以下の計算ツールは `src/` に外部依存なしの実装として収録されています。

- **[Paddy Rice · Net Irrigation Water Requirement Calculator](https://www.supercalculator.top/ja/calc/ag-02-023--ag-1140)** — `AG-1140` / `ag-02-023--ag-1140`
  - 入力パラメータ: et0 (mm/day), kc (empty), p_eff (mm/day)
  - 出力結果: et_c (mm/day), i_net (mm/day)
  - 準拠規格: `AUTH-AG-FAO56` · ソース: `src/ag-02-023--ag-1140.js`, `src/ag-02-023--ag-1140.py`
- **[養殖密度・水体収容限界計算機](https://www.supercalculator.top/ja/calc/stocking-density--ag-015)** — `AG-015` / `stocking-density--ag-015`
  - 入力パラメータ: area (m2), volume (m3), fish_count (empty), avg_weight (g), survival_rate (%), system_type (empty), do_supply (kg/d), oxygen_consumption_rate (kg/kg/d)
  - 出力結果: area_density (尾/m²), biomass_density (kg/m³), effective_count (尾), total_biomass_kg (kg), max_carrying_capacity (kg), area_density_ratio (-), biomass_density_ratio (-)
  - 準拠規格: `REF-AG-LEGACY` · ソース: `src/stocking-density--ag-015.js`, `src/stocking-density--ag-015.py`

## リポジトリ構成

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

## 完全レポート

- 完全レポート (データ比較レポート): [https://www.supercalculator.top/ja/insights/ag-02-threshold-irrigation-net-water-demand-case-23](https://www.supercalculator.top/ja/insights/ag-02-threshold-irrigation-net-water-demand-case-23)

## クイック実行

```bash
# sample_cases で全計算ツールを連続実行
node src/run_all.js

# 単一計算ツール（Node、CommonJS）
node -e 'const {calculate}=require("./src/ag-02-023--ag-1140.js"); console.log(calculate({"et0":5,"kc":1.2,"p_eff":3}, {"et0":"mm/day","kc":"empty","p_eff":"mm/day"}));'

# 単一計算ツール（Python）
python -c "import runpy; m=runpy.run_path('src/ag-02-023--ag-1140.py'); print(m['calculate']({'et0': 5, 'kc': 1.2, 'p_eff': 3}, {'et0': 'mm/day', 'kc': 'empty', 'p_eff': 'mm/day'}))"
```

## 引用と DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## ライセンス

MIT © TRANSCEND DATA LLC. LICENSE を参照。
