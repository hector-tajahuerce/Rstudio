# PruebaRstudio · Galería de visualización de datos

Galería Quarto con **38 visualizaciones distintas en R** (`ggplot2`, `circlize`, `ggridges`, `treemapify`, `ggalluvial`, `maps`, `hexbin`) sobre gasto militar internacional (SIPRI), flujos de armamento y resultados de las elecciones generales de España del 29-N de 2026.

Web publicada: https://hector-tajahuerce.github.io/pruebaRstudio/

## Regenerar la web

```sh
Rscript scripts/prepare_sipri.R
quarto render
```
