# Defense & Policy Data Visualization Suite (`pruebaRstudio`)

Reproducible Quarto and R data visualization gallery (**`88` distinct visualizations**) covering international military expenditure, bilateral arms transfers, electoral disproportionality, macroeconomics, global development, climate trends, and statistical methods.

- **Live Gallery:** [hector-tajahuerce.github.io/pruebaRstudio](https://hector-tajahuerce.github.io/pruebaRstudio/)

---

## Thematic Coverage (`88` Entries)

- **Defense & Arms Transfers (`30` visualizations · `01–25`, `33–37`):**
  - Long-horizon military spending (`% GDP`, constant 2024 USD, per-capita, public expenditure share, regional totals) using the **SIPRI Military Expenditure Database (`1949–2025`)**.
  - Bilateral major conventional weapons flows (TIV) using the **SIPRI Arms Transfers Database (`2014–2025`)**, including alluvial flow diagrams, exporter share donuts, and dependency matrices.
- **Spanish General Election Mechanics (`8` visualizations · `26–32`, `38`):**
  - Seat allocation, turnout, disproportionality, seat vote-cost across `52` provinces and `19` autonomous communities/cities from Spain's **29-N 2026 General Election** (Ministry of the Interior data).
- **Macroeconomics, Development, Climate & Statistical Methods (`50` visualizations · `39–88`):**
  - Preston curves, unemployment & recession timelines, CO₂ seasonality, survival curves, and bivariate statistical diagnostics.

---

## Tooling & Reproducibility

- **Stack:** `R`, `Quarto`, `ggplot2`, `circlize`, `ggridges`, `treemapify`, `ggalluvial`, `maps`, `hexbin`.

```bash
# Rebuild prepared SIPRI datasets and render the full Quarto gallery
Rscript scripts/prepare_sipri.R
quarto render
```
