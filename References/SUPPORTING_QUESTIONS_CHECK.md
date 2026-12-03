# Check of the supporting questions: generation mix (A) and drivers (B)

Checked 30 November 2026. This verifies every number in `ANSWERS_GENERATION_MIX_AND_DRIVERS.md` against (1) the archive's `Datasets/analysis_country_year.csv` and (2) public data downloaded on the same day. No project script or notebook was run; the check used a separate script.

## Sources used for the check

| Data | Source (downloaded 30 Nov 2026) |
|---|---|
| Final electricity consumption (E) | `Datasets/analysis_country_year.csv`, column `FEC` (UN M49 codes; France = 251 France-Monaco) |
| Population | World Bank WDI `SP.POP.TOTL` (API, last updated 11 Nov 2026) |
| GDP, PPP | World Bank WDI `NY.GDP.MKTP.PP.KD`, **constant 2021 international $** |
| Generation by fuel (TWh) | Our World in Data, `electricity-prod-source-stacked` (Ember / Energy Institute) |
| Carbon intensity (gCO₂/kWh) | Our World in Data, `carbon-intensity-electricity` |

## Results

| Section | Claims checked | Result |
|---|---|---|
| B.4 consumption growth, 11 countries | E growth 2000→2022 | **All match** the archive data to 0.1 |
| B.4 additivity | population + income/person + E/GDP = E growth | **Holds** within 0.1 for all 11 |
| B.4 population and income parts | 22 values vs World Bank | **All match** to 0.1 |
| B.4 intensity (E/GDP) part | 11 values (residual) | **All match** to 0.1 |
| A.2 world generation | Total 15,279 → 28,918 TWh (+89%); 9 fuel shares and TWh, 2000 and 2022 | **All match** |
| A.3 six regions | Growth and 2022 shares | **All match** |
| A.3 notable shifts | Coal/gas/wind/solar changes | **Match, except one** (below) |
| A.4 ten countries | Growth and top-4 shares 2022 | **All match** |
| A.4 carbon intensity | 8 entities, 2000 and 2022 | **All match** |
| A.5 generation vs consumption | 28,918 vs 24,936.331 TWh; gap ≈ 3,982 TWh (13.8%) | **Matches** |

## Corrections needed in `ANSWERS_GENERATION_MIX_AND_DRIVERS.md`

1. **B.4 units.** The "E growth" column is in **log points** (100 × ln(E₂₀₂₂/E₂₀₀₀)), not percent. The column and the "+" values are labelled "%" in the table. Ordinary percentage growth is much larger for fast-growing countries: China +609.6% (196.0 log points), India +343.3% (148.9), Indonesia +271.5% (131.2), South Korea +105.9% (72.2). For small changes the two are close (US +14.5% vs 13.5 log points).
2. **B.2 price base.** The GDP series is the World Bank's constant **2021** international dollars (`NY.GDP.MKTP.PP.KD`), not 2011 prices. The values match the 2021-price series exactly.
3. **A.3 Africa.** Gas generation grew 4.3-fold (×4.29), not "tripled". Coal's share fell from 48% to 26% ("halved" is fair).

## Limits

- The OWID and World Bank files are not stored in the archive; the check is against the 30 Nov 2026 releases. Later revisions may change values slightly.
- The decomposition is an arithmetic identity. It shows how much each factor accounts for, not why the factors moved (associations, not causes).
- Generation is not final consumption; generation-mix shares must not be applied to the four consumption sectors.
- France: consumption uses UN code 251 (France-Monaco) while World Bank uses France only; Monaco's effect is negligible at this precision.
