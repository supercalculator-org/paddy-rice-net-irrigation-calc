[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | **Français** | [Español](README.es.md)

# De 0 à 30.0848 mm/day : même moteur d'irrigation, quatre jeux de paramètres, une falaise

[![Domain](https://img.shields.io/badge/domain-Agriculture-%26-Food-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-AG-02-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Citez ou téléchargez ce dépôt via les trois DOI enregistrés ci-dessus.

**Changez seulement et0 et kc : la demande nette d'irrigation passe d'un zéro absorbé par les pluies efficaces à une limite franchie de 30.0848 mm/day.**

| Champ | Valeur |
| --- | --- |
| Type de contenu | `data_trend_report` (trend) |
| Domaine | Agriculture & Food / 农业与食品 (`AG`) |
| Sous-catégorie | Irrigation & Crop Water / 灌溉与需水 (`AG-02`) |
| Calculateurs associés | 2 |
| ID de l’article | `TRD-00046` |
| Licence | MIT © TRANSCEND DATA LLC |

## Points clés

> La bande sûre est ramenée à 0, la bande critique déclenche l'indice de seuil 2, et la limite BLOCK atteint 30.0848 mm/day — 6,1× la bande d'alerte.

### Questions traitées dans le rapport complet

- **Pourquoi la demande nette d'irrigation est-elle de 0 dans la bande sûre ?**
- **Qu'est-ce qui déclenche la bande critique ?**
- **La valeur de 30.0848 mm/day de la limite BLOCK peut-elle servir à des décisions de production ?**
- **Quelle norme ce moteur suit-il ?**

## Matrice des formules et paramètres

### Entrées

| Calculateur | Clé d’entrée | Type | Valeur par défaut | Unité | Unités autorisées |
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

### Sorties

| Calculateur | Clé de sortie | Unité | Précision | Sortie principale |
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

### Formules principales (extraites des étapes src/)

| Calculateur | Formule |
| --- | --- |
| `ag-02-023--ag-1140` | — |
| `stocking-density--ag-015` | — |

## Calculateurs associés

Chaque calculateur ci-dessous est une implémentation réelle sans dépendance externe dans `src/`.

- **[Paddy Rice · Net Irrigation Water Requirement Calculator](https://www.supercalculator.top/fr/calc/ag-02-023--ag-1140)** — `AG-1140` / `ag-02-023--ag-1140`
  - Entrées: et0 (mm/day), kc (empty), p_eff (mm/day)
  - Sorties: et_c (mm/day), i_net (mm/day)
  - Référence normative: `AUTH-AG-FAO56` · Source: `src/ag-02-023--ag-1140.js`, `src/ag-02-023--ag-1140.py`
- **[Calculateur de densité d'élevage et de capacité de charge](https://www.supercalculator.top/fr/calc/stocking-density--ag-015)** — `AG-015` / `stocking-density--ag-015`
  - Entrées: area (m2), volume (m3), fish_count (empty), avg_weight (g), survival_rate (%), system_type (empty), do_supply (kg/d), oxygen_consumption_rate (kg/kg/d)
  - Sorties: area_density (尾/m²), biomass_density (kg/m³), effective_count (尾), total_biomass_kg (kg), max_carrying_capacity (kg), area_density_ratio (-), biomass_density_ratio (-)
  - Référence normative: `REF-AG-LEGACY` · Source: `src/stocking-density--ag-015.js`, `src/stocking-density--ag-015.py`

## Structure du dépôt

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

## Rapport complet

- Rapport complet (rapport de comparaison de données): [https://www.supercalculator.top/fr/insights/ag-02-threshold-irrigation-net-water-demand-case-23](https://www.supercalculator.top/fr/insights/ag-02-threshold-irrigation-net-water-demand-case-23)

## Démarrage rapide

```bash
# Exécuter tous les calculateurs avec leurs sample_cases
node src/run_all.js

# Un calculateur (Node, CommonJS)
node -e 'const {calculate}=require("./src/ag-02-023--ag-1140.js"); console.log(calculate({"et0":5,"kc":1.2,"p_eff":3}, {"et0":"mm/day","kc":"empty","p_eff":"mm/day"}));'

# Un calculateur (Python)
python -c "import runpy; m=runpy.run_path('src/ag-02-023--ag-1140.py'); print(m['calculate']({'et0': 5, 'kc': 1.2, 'p_eff': 3}, {'et0': 'mm/day', 'kc': 'empty', 'p_eff': 'mm/day'}))"
```

## Citation et DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Licence

MIT © TRANSCEND DATA LLC. Voir LICENSE.
