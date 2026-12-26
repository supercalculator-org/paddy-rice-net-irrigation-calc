---
name: 0-to-30-0848-mm-day-one-irrigation-engine-four-parameter-sets-a-cliff
description: 'Data comparison report: 0 to 30.0848 mm/day: one irrigation engine, four parameter sets, a cliff. 2 dependency-free calculators with step-by-step formulas, units, thresholds and sample cases. Run python/node scripts under src/ locally; no network access required.'
triggers:
  - '0 to 30.0848 mm/day: one irrigation engine, four parameter sets, a cliff'
  - 'net irrigation demand'
  - 'paddy field irrigation'
  - 'FAO-56 crop coefficient'
  - 'reference evapotranspiration et0'
  - 'irrigation threshold'
  - 'ag-02-023--ag-1140'
  - 'stocking-density--ag-015'
---

# 0 to 30.0848 mm/day: one irrigation engine, four parameter sets, a cliff

[![Domain](https://img.shields.io/badge/domain-Agriculture-%26-Food-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-AG-02-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

Change only et0 and kc, and net irrigation demand jumps from being wiped out by effective rainfall to a 30.0848 mm/day boundary breach.

Domain: **Agriculture & Food / 农业与食品** (`AG`), sub-category `AG-02` (Irrigation & Crop Water). Article `TRD-00046`, key `ag-02-threshold-irrigation-net-water-demand-case-23`.

## What this skill provides

- 2 real calculators, each implemented as a pure function in `src/<slug>.js` (CommonJS `calculate(inputs, units)`) and `src/<slug>.py` (Python `calculate(inputs, units)`).
- Every call returns `{ outputs, steps, status, triggered_threshold_index }`; `steps` is a numbered, fully substituted formula chain suitable for audit trails.
- `data/sample_cases.json` holds 5 typical operating cases per calculator; `data/chart_data.json` (trend reports) holds the raw comparison series.
- Zero network calls, zero external dependencies, zero data retention.

## Tools, inputs and outputs

### `AG-1140` — Paddy Rice · Net Irrigation Water Requirement Calculator

- Slug: `ag-02-023--ag-1140` · Site: https://www.supercalculator.top/calc/ag-02-023--ag-1140 · Standard: `AUTH-AG-FAO56`
- Source: `src/ag-02-023--ag-1140.js` / `src/ag-02-023--ag-1140.py`
- Inputs:
  - `et0` (number, default `5`, unit `mm/day`, allowed: mm/day / mm/month / in/day)
  - `kc` (number, default `1.2`, unit `empty`, allowed: empty)
  - `p_eff` (number, default `3`, unit `mm/day`, allowed: mm/day / mm/month / in/day)
- Outputs:
  - `et_c` (unit `mm/day`, precision 3)
  - `i_net` (unit `mm/day`, precision 3, PRIMARY)

### `AG-015` — Stocking Density & Carrying Capacity Calculator

- Slug: `stocking-density--ag-015` · Site: https://www.supercalculator.top/calc/stocking-density--ag-015 · Standard: `REF-AG-LEGACY`
- Source: `src/stocking-density--ag-015.js` / `src/stocking-density--ag-015.py`
- Inputs:
  - `area` (number, default `1000`, unit `m2`, allowed: m2 / mu / ha / ft2)
  - `volume` (number, default `1500`, unit `m3`, allowed: m3 / L / gal)
  - `fish_count` (number, default `15000`, unit `empty`, allowed: empty)
  - `avg_weight` (number, default `250`, unit `g`, allowed: g / kg)
  - `survival_rate` (number, default `90`, unit `%`, allowed: %)
  - `system_type` (select, default `pond`, unit `empty`, allowed: empty)
  - `do_supply` (number, default `0`, unit `kg/d`, allowed: kg/d / g/d)
  - `oxygen_consumption_rate` (number, default `0`, unit `kg/kg/d`, allowed: kg/kg/d)
- Outputs:
  - `area_density` (unit `尾/m²`, precision 2, PRIMARY)
  - `biomass_density` (unit `kg/m³`, precision 3, PRIMARY)
  - `effective_count` (unit `尾`, precision 0)
  - `total_biomass_kg` (unit `kg`, precision 2)
  - `max_carrying_capacity` (unit `kg`, precision 2)
  - `area_density_ratio` (unit `-`, precision 3)
  - `biomass_density_ratio` (unit `-`, precision 3)

## When to use

- Answering quantitative questions in Agriculture & Food / Irrigation & Crop Water, especially unit conversions and threshold interpretation.
- Reproducing any number in the linked Insights article from first principles.
- Building an auditable calculation chain; each `steps` entry carries `formula`, `substituted`, `value` and `unit`.
- Cross-checking against the hosted calculators at https://www.supercalculator.top/calc/<slug> or exporting a PDF report with an audit chain.

## Commands (local scripts)

```bash
# Run every calculator against its sample_cases (no install needed)
node src/run_all.js

# One calculator, Node
node -e 'const {calculate}=require("./src/ag-02-023--ag-1140.js"); console.log(calculate({"et0":5,"kc":1.2,"p_eff":3}, {"et0":"mm/day","kc":"empty","p_eff":"mm/day"}));'

# One calculator, Python
python -c "import runpy; m=runpy.run_path('src/ag-02-023--ag-1140.py'); print(m['calculate']({'et0': 5, 'kc': 1.2, 'p_eff': 3}, {'et0': 'mm/day', 'kc': 'empty', 'p_eff': 'mm/day'}))"

# Open the offline interactive preview
# double-click preview.html (single file, no CDN)
```

## Citation & DOI

This repository is registered under three primary DOIs:

- Zenodo: [10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952)
- Kaggle: [10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451)
- HuggingFace: [10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Reference

- Full report: https://www.supercalculator.top/insights/ag-02-threshold-irrigation-net-water-demand-case-23
- MCP config example: `mcp-config.json` (stateless JSON-RPC, zero-retention)
- License: MIT © TRANSCEND DATA LLC
