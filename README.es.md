[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | **Español**

# De 0 a 30.0848 mm/day: mismo motor de riego, cuatro juegos de parámetros, un acantilado

[![Domain](https://img.shields.io/badge/domain-Agriculture-%26-Food-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-AG-02-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Cite o descargue este repositorio mediante los tres DOI registrados arriba.

**Cambia solo et0 y kc: la demanda neta de riego pasa de quedar anulada por la lluvia efectiva a una frontera superada de 30.0848 mm/day.**

| Campo | Valor |
| --- | --- |
| Tipo de contenido | `data_trend_report` (trend) |
| Dominio | Agriculture & Food / 农业与食品 (`AG`) |
| Subcategoría | Irrigation & Crop Water / 灌溉与需水 (`AG-02`) |
| Calculadoras relacionadas | 2 |
| ID del artículo | `TRD-00046` |
| Licencia | MIT © TRANSCEND DATA LLC |

## Conclusiones clave

> La banda segura se trunca a 0, la banda crítica activa el índice de umbral 2 y el límite BLOCK alcanza 30.0848 mm/day — 6,1× la banda de aviso.

### Preguntas respondidas en el informe completo

- **¿Por qué la demanda neta de riego es 0 en la banda segura?**
- **¿Qué activa la banda crítica?**
- **¿Se puede usar el valor de 30.0848 mm/day del límite BLOCK para decisiones de producción?**
- **¿Qué norma sigue este motor?**

## Matriz de fórmulas y parámetros

### Entradas

| Calculadora | Clave de entrada | Tipo | Valor por defecto | Unidad | Unidades permitidas |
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

### Salidas

| Calculadora | Clave de salida | Unidad | Precisión | Salida principal |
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

### Fórmulas principales (extraídas de los pasos en src/)

| Calculadora | Fórmula |
| --- | --- |
| `ag-02-023--ag-1140` | — |
| `stocking-density--ag-015` | — |

## Calculadoras relacionadas

Cada calculadora inferior es una implementación real sin dependencias externas en `src/`.

- **[Paddy Rice · Net Irrigation Water Requirement Calculator](https://www.supercalculator.top/es/calc/ag-02-023--ag-1140)** — `AG-1140` / `ag-02-023--ag-1140`
  - Entradas: et0 (mm/day), kc (empty), p_eff (mm/day)
  - Salidas: et_c (mm/day), i_net (mm/day)
  - Referencia normativa: `AUTH-AG-FAO56` · Código fuente: `src/ag-02-023--ag-1140.js`, `src/ag-02-023--ag-1140.py`
- **[Calculadora de densidad de cultivo y capacidad de carga](https://www.supercalculator.top/es/calc/stocking-density--ag-015)** — `AG-015` / `stocking-density--ag-015`
  - Entradas: area (m2), volume (m3), fish_count (empty), avg_weight (g), survival_rate (%), system_type (empty), do_supply (kg/d), oxygen_consumption_rate (kg/kg/d)
  - Salidas: area_density (尾/m²), biomass_density (kg/m³), effective_count (尾), total_biomass_kg (kg), max_carrying_capacity (kg), area_density_ratio (-), biomass_density_ratio (-)
  - Referencia normativa: `REF-AG-LEGACY` · Código fuente: `src/stocking-density--ag-015.js`, `src/stocking-density--ag-015.py`

## Estructura del repositorio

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

## Informe completo

- Informe completo (informe de comparación de datos): [https://www.supercalculator.top/es/insights/ag-02-threshold-irrigation-net-water-demand-case-23](https://www.supercalculator.top/es/insights/ag-02-threshold-irrigation-net-water-demand-case-23)

## Ejecución rápida

```bash
# Ejecutar todas las calculadoras con sus sample_cases
node src/run_all.js

# Una calculadora (Node, CommonJS)
node -e 'const {calculate}=require("./src/ag-02-023--ag-1140.js"); console.log(calculate({"et0":5,"kc":1.2,"p_eff":3}, {"et0":"mm/day","kc":"empty","p_eff":"mm/day"}));'

# Una calculadora (Python)
python -c "import runpy; m=runpy.run_path('src/ag-02-023--ag-1140.py'); print(m['calculate']({'et0': 5, 'kc': 1.2, 'p_eff': 3}, {'et0': 'mm/day', 'kc': 'empty', 'p_eff': 'mm/day'}))"
```

## Cita y DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Licencia

MIT © TRANSCEND DATA LLC. Véase LICENSE.
