"""Genera 36 entradas Quarto (entries/03-* a entries/38-*) con 36 tipos de gráficos distintos
en R/ggplot2 usando datos reales (SIPRI 1949–2025, SIPRI Arms Transfers 2014–2025 y
Elecciones Generales España 29-N 2026)."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
ENTRIES = ROOT / "entries"

HEADER = """---
title: "{title}"
image: miniatura.png
date: {date}
categories: [{cats}]
---

## Gráfico

```{{r}}
#| warning: false
#| message: false
#| fig-width: {w}
#| fig-height: {h}

{code}
p
```

## Fuente

{fuente}

## Nota metodológica

{nota}

```{{r}}
#| include: false

ggsave("miniatura.png", plot = p, width = {w}, height = {h}, dpi = 150, bg = "white")
```
"""

F_SIPRI = "SIPRI Military Expenditure Database (1949–2025). Disponible en: https://www.sipri.org/databases/milex"
F_ARMS  = "SIPRI Arms Transfers Database (2014–2025). Disponible en: https://www.sipri.org/databases/armstransfers"
F_29N   = "Ministerio del Interior (escrutinio provisional del 29 de noviembre de 2026, vía generales29n.com)."

CHARTS = [
    # 03 - Stacked Area Chart
    dict(
        slug="03-evolucion-gasto-regional",
        title="Evolución del gasto militar mundial por regiones (Área apilada)",
        date="2026-07-01",
        cats='"Defensa", "Series temporales", "Área apilada"',
        w=7.5, h=5,
        fuente=F_SIPRI,
        nota="Gasto militar agregado por gran región geográfica en miles de millones de dólares constantes de 2024 (1988–2025).",
        code="""library(readr); library(dplyr); library(ggplot2); library(scales)
reg <- read_csv("../../data/sipri_regional.csv", show_col_types = FALSE) %>%
  mutate(Region = factor(Region, levels = c("Americas", "Asia & Oceania", "Europe", "Middle East", "Africa")))
pal <- c("Americas"="#2B5C8F", "Asia & Oceania"="#D97B29", "Europe"="#2E7D5B", "Middle East"="#B53838", "Africa"="#7A6A9B")
p <- ggplot(reg, aes(year, usd_bn, fill = Region)) +
  geom_area(alpha = 0.9, color = "white", linewidth = 0.25) +
  scale_fill_manual(values = pal, name = NULL) +
  scale_y_continuous(labels = label_number(suffix = " B$")) +
  labs(title = "Gasto militar mundial por regiones (1988–2025)",
       subtitle = "Miles de millones de USD constantes de 2024", x = NULL, y = NULL) +
  theme_minimal(base_size = 11) +
  theme(legend.position = "bottom", panel.grid.minor = element_blank(),
        plot.title = element_text(face = "bold"))"""
    ),
    # 04 - Horizontal Bar Chart
    dict(
        slug="04-top15-gasto-militar-barras",
        title="Las 15 potencias con mayor gasto militar en 2024 (Barras horizontales)",
        date="2026-07-02",
        cats='"Defensa", "Ranking", "Barras"',
        w=7.5, h=5.5,
        fuente=F_SIPRI,
        nota="Los 15 países con mayor gasto militar en 2024 medido en miles de millones de dólares constantes de 2024.",
        code="""library(readr); library(dplyr); library(ggplot2); library(forcats)
df <- read_csv("../../data/sipri_milex.csv", show_col_types = FALSE) %>%
  filter(year == 2024, !is.na(const_usd_m)) %>%
  slice_max(const_usd_m, n = 15) %>%
  mutate(bn = const_usd_m / 1000, Country = fct_reorder(Country, bn))
p <- ggplot(df, aes(bn, Country)) +
  geom_col(fill = "#1F4E79", width = 0.72) +
  geom_text(aes(label = sprintf("%.1f B$", bn)), hjust = -0.12, size = 3.1, color = "grey25") +
  scale_x_continuous(expand = expansion(mult = c(0, 0.16))) +
  labs(title = "Top 15 países en gasto militar (2024)",
       subtitle = "Miles de millones de USD constantes de 2024", x = NULL, y = NULL) +
  theme_minimal(base_size = 11) +
  theme(panel.grid.major.y = element_blank(), panel.grid.minor = element_blank(),
        plot.title = element_text(face = "bold"))"""
    ),
    # 05 - Dumbbell Chart
    dict(
        slug="05-cambio-otan-dumbbell",
        title="Salto del esfuerzo de defensa en la OTAN: 2014 vs. 2024 (Mancuernas)",
        date="2026-07-03",
        cats='"Defensa", "OTAN", "Mancuernas"',
        w=7.5, h=6.5,
        fuente=F_SIPRI,
        nota="Comparación del gasto en defensa (% del PIB) en países de la OTAN entre la cumbre de Gales (2014) y 2024.",
        code="""library(readr); library(dplyr); library(tidyr); library(ggplot2); library(forcats)
otan <- c("United States of America","Poland","Estonia","Latvia","Lithuania","Greece","United Kingdom",
          "Finland","Denmark","Romania","Hungary","Germany","France","Norway","Netherlands",
          "Czechia","Slovakia","Bulgaria","Italy","Spain","Portugal","Belgium","Canada")
df <- read_csv("../../data/sipri_milex.csv", show_col_types = FALSE) %>%
  filter(Country %in% otan, year %in% c(2014, 2024), !is.na(gdp_share)) %>%
  select(Country, year, gdp_share) %>%
  pivot_wider(names_from = year, values_from = gdp_share, names_prefix = "y") %>%
  filter(!is.na(y2014), !is.na(y2024)) %>%
  mutate(Country = fct_reorder(Country, y2024))
p <- ggplot(df) +
  geom_vline(xintercept = 2, linetype = "dashed", color = "#B53838", linewidth = 0.5) +
  geom_segment(aes(x = y2014, xend = y2024, y = Country, yend = Country), color = "grey70", linewidth = 1.4) +
  geom_point(aes(x = y2014, y = Country, color = "2014"), size = 2.8) +
  geom_point(aes(x = y2024, y = Country, color = "2024"), size = 3.2) +
  scale_color_manual(values = c("2014" = "#8FA8C8", "2024" = "#1B4F72"), name = NULL) +
  labs(title = "Esfuerzo de defensa en la OTAN: 2014 frente a 2024",
       subtitle = "Gasto militar como % del PIB · Línea roja: objetivo del 2 %",
       x = "% del PIB", y = NULL) +
  theme_minimal(base_size = 10.5) +
  theme(legend.position = "top", panel.grid.minor = element_blank(),
        plot.title = element_text(face = "bold"))"""
    ),
    # 06 - Lollipop Chart
    dict(
        slug="06-gasto-per-capita-lollipop",
        title="Top 20 en gasto militar per cápita en 2024 (Lollipop)",
        date="2026-07-04",
        cats='"Defensa", "Ranking", "Lollipop"',
        w=7.5, h=6,
        fuente=F_SIPRI,
        nota="Gasto militar anual dividido por población total en USD corrientes de 2024 (20 valores más altos).",
        code="""library(readr); library(dplyr); library(ggplot2); library(forcats); library(scales)
df <- read_csv("../../data/sipri_milex.csv", show_col_types = FALSE) %>%
  filter(year == 2024, !is.na(per_capita)) %>%
  slice_max(per_capita, n = 20) %>%
  mutate(Country = fct_reorder(Country, per_capita))
p <- ggplot(df, aes(per_capita, Country)) +
  geom_segment(aes(x = 0, xend = per_capita, yend = Country), color = "grey75", linewidth = 0.9) +
  geom_point(color = "#9C2F2F", size = 3.3) +
  geom_text(aes(label = label_number(big.mark = ".", suffix = " $")(round(per_capita))),
            hjust = -0.22, size = 3, color = "grey25") +
  scale_x_continuous(expand = expansion(mult = c(0, 0.22))) +
  labs(title = "Gasto militar per cápita (Top 20, 2024)",
       subtitle = "Dólares estadounidenses por habitante", x = NULL, y = NULL) +
  theme_minimal(base_size = 10.5) +
  theme(panel.grid.major.y = element_blank(), panel.grid.minor = element_blank(),
        plot.title = element_text(face = "bold"))"""
    ),
    # 07 - Multi-Line Chart with Direct Labels (ggrepel)
    dict(
        slug="07-trayectorias-potencias-lineas",
        title="Trayectoria del gasto militar de las grandes potencias (Líneas)",
        date="2026-07-05",
        cats='"Defensa", "Series temporales", "Líneas"',
        w=7.5, h=5,
        fuente=F_SIPRI,
        nota="Evolución de 6 grandes actores estatales entre 1992 y 2024 en miles de millones de USD constantes de 2024.",
        code="""library(readr); library(dplyr); library(ggplot2); library(ggrepel)
paises <- c("United States of America", "China", "Russia", "India", "Germany", "France")
df <- read_csv("../../data/sipri_milex.csv", show_col_types = FALSE) %>%
  filter(Country %in% paises, year >= 1992, year <= 2024, !is.na(const_usd_m)) %>%
  mutate(bn = const_usd_m / 1000,
         etiqueta = recode(Country, "United States of America" = "EE. UU."))
ult <- df %>% group_by(etiqueta) %>% slice_max(year, n = 1)
pal <- c("EE. UU."="#1F4E79", "China"="#C0392B", "Russia"="#7D3C98", "India"="#D68910", "Germany"="#2E7D32", "France"="#2980B9")
p <- ggplot(df, aes(year, bn, color = etiqueta)) +
  geom_line(linewidth = 1.1) +
  geom_text_repel(data = ult, aes(label = sprintf("%s (%.0f B$)", etiqueta, bn)),
                  nudge_x = 1.2, direction = "y", hjust = 0, size = 3.2, segment.alpha = 0.4) +
  scale_color_manual(values = pal) +
  scale_x_continuous(limits = c(1992, 2031), breaks = seq(1995, 2025, 5)) +
  labs(title = "Trayectorias del gasto militar (1992–2024)",
       subtitle = "Miles de millones de USD constantes de 2024", x = NULL, y = "Miles de millones USD") +
  theme_minimal(base_size = 11) +
  theme(legend.position = "none", panel.grid.minor = element_blank(),
        plot.title = element_text(face = "bold"))"""
    ),
    # 08 - Ridgeline Plot (ggridges)
    dict(
        slug="08-distribucion-pib-ridgeline",
        title="Distribución global del gasto en defensa por década (Ridgeline)",
        date="2026-07-06",
        cats='"Defensa", "Distribución", "Ridgeline"',
        w=7.5, h=5.5,
        fuente=F_SIPRI,
        nota="Densidad del gasto militar como % del PIB entre todos los países con datos disponibles por década (valores acotados al 8 % para legibilidad).",
        code="""library(readr); library(dplyr); library(ggplot2); library(ggridges)
df <- read_csv("../../data/sipri_milex.csv", show_col_types = FALSE) %>%
  filter(year >= 1960, year <= 2024, !is.na(gdp_share), gdp_share <= 8) %>%
  mutate(decada = paste0(floor(year / 10) * 10, "s"))
p <- ggplot(df, aes(x = gdp_share, y = decada, fill = after_stat(x))) +
  geom_density_ridges_gradient(scale = 2.1, rel_min_height = 0.01, color = "white", linewidth = 0.4) +
  scale_fill_viridis_c(option = "C", name = "% PIB") +
  labs(title = "Distribución mundial del gasto militar por década",
       subtitle = "% del PIB (países entre 0 % y 8 % del PIB)", x = "% del PIB", y = NULL) +
  theme_minimal(base_size = 11) +
  theme(legend.position = "none", panel.grid.minor = element_blank(),
        plot.title = element_text(face = "bold"))"""
    ),
    # 09 - Scatter Plot + Regression
    dict(
        slug="09-dispersion-pib-vs-gobierno",
        title="Esfuerzo militar sobre PIB vs. gasto público en 2024 (Dispersión)",
        date="2026-07-07",
        cats='"Defensa", "Relaciones", "Dispersión"',
        w=7.5, h=5.5,
        fuente=F_SIPRI,
        nota="Relación lineal entre gasto militar como % del PIB y como % del gasto público total en 2024 (se excluyen valores extremos > 12 % PIB).",
        code="""library(readr); library(dplyr); library(ggplot2); library(ggrepel)
df <- read_csv("../../data/sipri_milex.csv", show_col_types = FALSE) %>%
  filter(year == 2024, !is.na(gdp_share), !is.na(govt_share), gdp_share < 12, govt_share < 40)
dest <- df %>% filter(Country %in% c("United States of America","Poland","Israel","Spain","Germany","France","Russia","South Korea","Saudi Arabia","India"))
p <- ggplot(df, aes(gdp_share, govt_share)) +
  geom_smooth(method = "lm", se = TRUE, color = "#B53838", fill = "#F2D7D5", linewidth = 0.8) +
  geom_point(alpha = 0.65, color = "#2C3E50", size = 2.2) +
  geom_text_repel(data = dest, aes(label = Country), size = 3, color = "#1B2631", max.overlaps = 15) +
  labs(title = "Gasto militar: % del PIB frente a % del gasto público (2024)",
       subtitle = "Cada punto representa un país · Recta de regresión lineal",
       x = "% del PIB", y = "% del gasto público") +
  theme_minimal(base_size = 11) +
  theme(panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    # 10 - Bubble Chart
    dict(
        slug="10-burbujas-percapita-pib-total",
        title="Tres dimensiones del gasto militar: PIB, per cápita y volumen (Burbujas)",
        date="2026-07-08",
        cats='"Defensa", "Relaciones", "Burbujas"',
        w=7.5, h=5.5,
        fuente=F_SIPRI,
        nota="Eje X: % del PIB; eje Y: gasto per cápita (escala logarítmica); tamaño de burbuja proporcional al gasto total en USD constantes de 2024.",
        code="""library(readr); library(dplyr); library(ggplot2); library(ggrepel); library(scales)
df <- read_csv("../../data/sipri_milex.csv", show_col_types = FALSE) %>%
  filter(year == 2024, !is.na(gdp_share), !is.na(per_capita), !is.na(const_usd_m),
         gdp_share < 10, per_capita > 10) %>%
  mutate(bn = const_usd_m / 1000)
top_lbl <- df %>% slice_max(bn, n = 12)
p <- ggplot(df, aes(gdp_share, per_capita, size = bn)) +
  geom_point(alpha = 0.55, color = "#1F618D", fill = "#5499C7", shape = 21, stroke = 0.7) +
  geom_text_repel(data = top_lbl, aes(label = Country), size = 3, color = "grey15", show.legend = FALSE) +
  scale_y_log10(labels = label_number(suffix = " $")) +
  scale_size_area(max_size = 16, name = "Gasto (B$)") +
  labs(title = "Intensidad relativa vs. gasto por habitante (2024)",
       subtitle = "Tamaño proporcional al volumen total de gasto militar",
       x = "% del PIB", y = "Gasto per cápita (USD, escala log)") +
  theme_minimal(base_size = 11) +
  theme(panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    # 11 - World Choropleth Map
    dict(
        slug="11-mapa-coropletas-defensa",
        title="Mapa mundial del gasto en defensa sobre el PIB (Mapa coroplético)",
        date="2026-07-09",
        cats='"Defensa", "Mapas", "Coropletas"',
        w=8, h=4.8,
        fuente=F_SIPRI,
        nota="Cartografía base de `maps::map_data('world')` cruzada con los valores de % PIB de SIPRI en 2024 (escala acotada al 6 % para distinguir variación global).",
        code="""library(readr); library(dplyr); library(ggplot2); library(maps)
df <- read_csv("../../data/sipri_milex.csv", show_col_types = FALSE) %>%
  filter(year == 2024, !is.na(gdp_share)) %>%
  mutate(region = recode(Country,
    "United States of America" = "USA", "United Kingdom" = "UK",
    "Türkiye" = "Turkey", "Czechia" = "Czech Republic",
    "Viet Nam" = "Vietnam", "Korea, South" = "South Korea"))
mundo <- map_data("world") %>% filter(region != "Antarctica") %>%
  left_join(df %>% select(region, gdp_share), by = "region")
p <- ggplot(mundo, aes(long, lat, group = group, fill = pmin(gdp_share, 6))) +
  geom_polygon(color = "white", linewidth = 0.12) +
  coord_quickmap(ylim = c(-55, 80)) +
  scale_fill_viridis_c(option = "mako", direction = -1, na.value = "grey90",
                       name = "% PIB (tope 6 %)") +
  labs(title = "Gasto militar como porcentaje del PIB (2024)",
       subtitle = "Escala continua acotada al 6 % del PIB · Gris: sin dato") +
  theme_void(base_size = 10.5) +
  theme(legend.position = "bottom", legend.key.width = unit(1.6, "cm"),
        plot.title = element_text(face = "bold", margin = margin(b = 4)),
        plot.subtitle = element_text(margin = margin(b = 8)))"""
    ),
    # 12 - Treemap (treemapify)
    dict(
        slug="12-treemap-gasto-mundial",
        title="Cuota de cada potencia en el gasto militar global (Treemap)",
        date="2026-07-10",
        cats='"Defensa", "Composición", "Treemap"',
        w=7.5, h=5.5,
        fuente=F_SIPRI,
        nota="Proporción del gasto militar mundial (2024, USD constantes) correspondiente a los 18 países líderes y el resto del mundo.",
        code="""library(readr); library(dplyr); library(ggplot2); library(treemapify)
df <- read_csv("../../data/sipri_milex.csv", show_col_types = FALSE) %>%
  filter(year == 2024, !is.na(const_usd_m)) %>%
  mutate(bn = const_usd_m / 1000) %>%
  arrange(desc(bn))
tot <- sum(df$bn)
top18 <- df %>% slice_head(n = 18) %>% select(Country, bn)
resto <- tibble(Country = "Resto del mundo", bn = tot - sum(top18$bn))
tm <- bind_rows(top18, resto) %>%
  mutate(pct = 100 * bn / tot,
         lbl = sprintf("%s\\n%.1f %%", recode(Country, "United States of America" = "EE. UU."), pct))
p <- ggplot(tm, aes(area = bn, fill = pct, label = lbl)) +
  geom_treemap(color = "white", linewidth = 1.2) +
  geom_treemap_text(color = "white", place = "centre", reflow = TRUE, min.size = 6) +
  scale_fill_gradient(low = "#5D8AA8", high = "#102A43") +
  labs(title = "Reparto del gasto militar mundial (2024)",
       subtitle = "Superficie proporcional al gasto en USD constantes") +
  theme_minimal(base_size = 11) +
  theme(legend.position = "none", plot.title = element_text(face = "bold"))"""
    ),
    # 13 - Slopegraph
    dict(
        slug="13-pendientes-otan-slopegraph",
        title="Cambio de esfuerzo militar en aliados europeos (Slopegraph)",
        date="2026-07-11",
        cats='"Defensa", "OTAN", "Slopegraph"',
        w=7, h=6,
        fuente=F_SIPRI,
        nota="Comparación directa del % PIB destinado a defensa entre 2014 y 2024 en diez países europeos de la OTAN.",
        code="""library(readr); library(dplyr); library(ggplot2); library(ggrepel)
sel <- c("Poland","Estonia","Greece","United Kingdom","Germany","France","Italy","Spain","Netherlands","Romania")
df <- read_csv("../../data/sipri_milex.csv", show_col_types = FALSE) %>%
  filter(Country %in% sel, year %in% c(2014, 2024), !is.na(gdp_share))
p <- ggplot(df, aes(factor(year), gdp_share, group = Country, color = Country == "Spain")) +
  geom_line(linewidth = 1) +
  geom_point(size = 2.6) +
  geom_text_repel(data = filter(df, year == 2014), aes(label = sprintf("%s (%.1f%%)", Country, gdp_share)),
                  nudge_x = -0.15, hjust = 1, direction = "y", size = 3) +
  geom_text_repel(data = filter(df, year == 2024), aes(label = sprintf("%s (%.1f%%)", Country, gdp_share)),
                  nudge_x = 0.15, hjust = 0, direction = "y", size = 3) +
  scale_color_manual(values = c("FALSE" = "#4A6572", "TRUE" = "#C0392B")) +
  labs(title = "De 2014 a 2024: ascenso del gasto en defensa en Europa",
       subtitle = "Porcentaje del PIB · España destacada en rojo", x = NULL, y = "% del PIB") +
  theme_minimal(base_size = 11) +
  theme(legend.position = "none", panel.grid.minor = element_blank(),
        plot.title = element_text(face = "bold"))"""
    ),
    # 14 - Diverging Bar Chart
    dict(
        slug="14-divergente-crecimiento-defensa",
        title="Variación real del gasto militar en Europa 2014–2024 (Barras divergentes)",
        date="2026-07-12",
        cats='"Defensa", "Europa", "Barras divergentes"',
        w=7.5, h=6,
        fuente=F_SIPRI,
        nota="Cambio porcentual en dólares constantes de 2024 entre 2014 y 2024 (se excluye Ucrania por escala extraordinaria de guerra).",
        code="""library(readr); library(dplyr); library(tidyr); library(ggplot2); library(forcats)
eur <- c("Poland","Lithuania","Latvia","Estonia","Hungary","Romania","Slovakia","Finland","Sweden",
         "Czechia","Germany","Netherlands","Denmark","Norway","Spain","France","Italy","United Kingdom",
         "Portugal","Belgium","Greece","Austria","Switzerland","Ireland")
df <- read_csv("../../data/sipri_milex.csv", show_col_types = FALSE) %>%
  filter(Country %in% eur, year %in% c(2014, 2024), !is.na(const_usd_m)) %>%
  select(Country, year, const_usd_m) %>%
  pivot_wider(names_from = year, values_from = const_usd_m, names_prefix = "y") %>%
  mutate(chg = 100 * (y2024 - y2014) / y2014,
         Country = fct_reorder(Country, chg))
p <- ggplot(df, aes(chg, Country, fill = chg >= 100)) +
  geom_vline(xintercept = 0, color = "grey40") +
  geom_col(width = 0.72) +
  geom_text(aes(label = sprintf("%+.0f %%", chg)), hjust = -0.1, size = 2.9, color = "grey25") +
  scale_fill_manual(values = c("FALSE" = "#3B7A9E", "TRUE" = "#B53838"),
                    labels = c("< 100 %", ">= 100 % (más que duplica)"), name = NULL) +
  scale_x_continuous(expand = expansion(mult = c(0.05, 0.18))) +
  labs(title = "Crecimiento real del gasto militar europeo (2014–2024)",
       subtitle = "Variación porcentual en dólares constantes de 2024", x = "Variación (%)", y = NULL) +
  theme_minimal(base_size = 10.5) +
  theme(legend.position = "top", panel.grid.major.y = element_blank(),
        panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    # 15 - Violin + Boxplot
    dict(
        slug="15-violin-regiones-defensa",
        title="Dispersión del esfuerzo militar por bloque geográfico (Violín + Boxplot)",
        date="2026-07-13",
        cats='"Defensa", "Distribución", "Violín"',
        w=7.5, h=5,
        fuente=F_SIPRI,
        nota="Distribución del gasto en defensa (% PIB) en 2024 agrupando países en bloques geopolíticos ilustrativos.",
        code="""library(readr); library(dplyr); library(ggplot2)
df <- read_csv("../../data/sipri_milex.csv", show_col_types = FALSE) %>%
  filter(year == 2024, !is.na(gdp_share), gdp_share <= 9) %>%
  mutate(Grupo = case_when(
    Country %in% c("United States of America","Canada","United Kingdom","France","Germany","Italy","Spain","Poland","Netherlands","Belgium","Portugal","Norway","Denmark","Greece","Romania","Hungary","Czechia","Slovakia","Bulgaria","Croatia","Estonia","Latvia","Lithuania","Finland","Sweden") ~ "OTAN",
    Country %in% c("Saudi Arabia","Israel","United Arab Emirates","Qatar","Kuwait","Oman","Jordan","Iraq","Iran","Egypt","Algeria","Morocco","Türkiye") ~ "MENA",
    Country %in% c("China","India","Japan","South Korea","Australia","Pakistan","Indonesia","Singapore","Taiwan","Viet Nam","Thailand","Philippines") ~ "Indo-Pacífico",
    TRUE ~ "Resto"
  ))
p <- ggplot(df, aes(Grupo, gdp_share, fill = Grupo)) +
  geom_violin(alpha = 0.55, color = NA, trim = FALSE) +
  geom_boxplot(width = 0.16, fill = "white", outlier.size = 1.4, color = "grey25") +
  scale_fill_manual(values = c("OTAN"="#2B5C8F", "MENA"="#B53838", "Indo-Pacífico"="#D97B29", "Resto"="#7F8C8D")) +
  labs(title = "Distribución del gasto militar (% PIB) por bloque (2024)",
       subtitle = "Violín de densidad y diagrama de caja interior", x = NULL, y = "% del PIB") +
  theme_minimal(base_size = 11) +
  theme(legend.position = "none", panel.grid.minor = element_blank(),
        plot.title = element_text(face = "bold"))"""
    ),
    # 16 - Cleveland Dot Plot
    dict(
        slug="16-dotplot-exportadores-armas",
        title="Principales exportadores de armas mayores 2014–2025 (Cleveland Dot Plot)",
        date="2026-07-14",
        cats='"Armas", "Ranking", "Dot Plot"',
        w=7.5, h=4.8,
        fuente=F_ARMS,
        nota="Suma de transferencias mayores (en miles de millones TIV) en los flujos principales del periodo 2014–2025.",
        code="""library(readr); library(dplyr); library(ggplot2); library(forcats); library(scales)
df <- read_csv("../../data/flows_import-export-top_2014-2025.csv", show_col_types = FALSE) %>%
  group_by(from) %>% summarise(tiv = sum(value), .groups = "drop") %>%
  mutate(from = fct_reorder(from, tiv))
p <- ggplot(df, aes(tiv, from)) +
  geom_point(color = "#1B4F72", size = 4) +
  geom_text(aes(label = label_number(big.mark = ".", suffix = " TIV")(round(tiv))),
            hjust = -0.2, size = 3.2, color = "grey25") +
  scale_x_continuous(expand = expansion(mult = c(0.05, 0.25))) +
  labs(title = "Exportadores de armas mayores (2014–2025)",
       subtitle = "Volumen agregado en millones de TIV (flujos principales)", x = "Millones TIV", y = NULL) +
  theme_minimal(base_size = 11) +
  theme(panel.grid.major.y = element_line(linetype = "dotted", color = "grey80"),
        panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    # 17 - Alluvial / Sankey Diagram (ggalluvial)
    dict(
        slug="17-aluvial-flujos-armas",
        title="Corredores de exportación e importación de armas (Aluvial / Sankey)",
        date="2026-07-15",
        cats='"Armas", "Flujos", "Aluvial"',
        w=8, h=5.5,
        fuente=F_ARMS,
        nota="Principales transferencias bilaterales de armas (value >= 3.000 TIV) entre exportador y receptor en 2014–2025.",
        code="""library(readr); library(dplyr); library(ggplot2); library(ggalluvial)
df <- read_csv("../../data/flows_import-export-top_2014-2025.csv", show_col_types = FALSE) %>%
  filter(value >= 3000)
p <- ggplot(df, aes(axis1 = from, axis2 = to, y = value)) +
  geom_alluvium(aes(fill = from), width = 0.2, alpha = 0.72) +
  geom_stratum(width = 0.22, fill = "grey95", color = "grey45") +
  geom_text(stat = "stratum", aes(label = after_stat(stratum)), size = 2.9) +
  scale_x_discrete(limits = c("Exportador", "Importador"), expand = c(0.12, 0.05)) +
  scale_fill_brewer(palette = "Set2", name = "Exportador") +
  labs(title = "Principales flujos bilaterales de armas (2014–2025)",
       subtitle = "Flujos >= 3.000 millones TIV", y = "Millones TIV", x = NULL) +
  theme_minimal(base_size = 11) +
  theme(legend.position = "none", panel.grid = element_blank(),
        plot.title = element_text(face = "bold"))"""
    ),
    # 18 - Balloon / Matrix Plot
    dict(
        slug="18-matriz-dependencia-armas",
        title="Dependencia armamentística por proveedor y receptor (Matriz de puntos)",
        date="2026-07-16",
        cats='"Armas", "Matrices", "Dependencia"',
        w=8, h=5.8,
        fuente=F_ARMS,
        nota="Tamaño y color del punto reflejan el % que supone cada proveedor sobre las importaciones totales del receptor (2014–2025).",
        code="""library(readr); library(dplyr); library(ggplot2)
df <- read_csv("../../data/flows_import-export-top_2014-2025.csv", show_col_types = FALSE) %>%
  filter(pct >= 12)
p <- ggplot(df, aes(from, to, size = pct, color = pct)) +
  geom_point(alpha = 0.88) +
  scale_size_area(max_size = 10, name = "% imp.") +
  scale_color_viridis_c(option = "B", direction = -1, name = "% imp.") +
  labs(title = "Matriz de dependencia de importación de armas (2014–2025)",
       subtitle = "Cuota de cada exportador sobre el total importado por receptor (>= 12 %)",
       x = "Exportador", y = "Receptor") +
  theme_minimal(base_size = 10) +
  theme(axis.text.x = element_text(angle = 35, hjust = 1),
        plot.title = element_text(face = "bold"))"""
    ),
    # 19 - 100% Stacked Bar Chart
    dict(
        slug="19-barras-apiladas-100-armas",
        title="Diversificación vs. monopolio de proveedores de armas (Apiladas 100 %)",
        date="2026-07-17",
        cats='"Armas", "Composición", "Barras apiladas"',
        w=7.5, h=5.8,
        fuente=F_ARMS,
        nota="Cuota relativa de los principales proveedores en cada gran importador de armas mayores (2014–2025).",
        code="""library(readr); library(dplyr); library(ggplot2); library(forcats)
df <- read_csv("../../data/flows_import-export-top_2014-2025.csv", show_col_types = FALSE) %>%
  mutate(prov = ifelse(from %in% c("United States","Russia","France","China","Germany"), from, "Otros")) %>%
  group_by(to, prov) %>% summarise(val = sum(value), .groups = "drop")
orden <- df %>% group_by(to) %>% summarise(tot = sum(val)) %>% arrange(tot) %>% pull(to)
df <- df %>% mutate(to = factor(to, levels = orden))
pal <- c("United States"="#2B5C8F", "Russia"="#AD3B3B", "France"="#3B82A6", "China"="#C97A2B", "Germany"="#4A8A4A", "Otros"="#A8A8A8")
p <- ggplot(df, aes(val, to, fill = prov)) +
  geom_col(position = "fill", width = 0.74, color = "white", linewidth = 0.25) +
  scale_x_continuous(labels = scales::percent) +
  scale_fill_manual(values = pal, name = NULL) +
  labs(title = "Composición de proveedores por gran importador (2014–2025)",
       subtitle = "Proporción sobre los principales flujos registrados por SIPRI", x = NULL, y = NULL) +
  theme_minimal(base_size = 10.5) +
  theme(legend.position = "top", panel.grid.minor = element_blank(),
        plot.title = element_text(face = "bold"))"""
    ),
    # 20 - Small Multiples (Faceted Sparklines)
    dict(
        slug="20-pequenos-multiplos-europa",
        title="Evolución del gasto en defensa en 12 países europeos (Pequeños múltiplos)",
        date="2026-07-18",
        cats='"Defensa", "Europa", "Pequeños múltiplos"',
        w=8, h=5.5,
        fuente=F_SIPRI,
        nota="Serie 2000–2024 de % PIB dedicado a defensa en 12 países europeos; línea horizontal roja en el objetivo del 2 % de la OTAN.",
        code="""library(readr); library(dplyr); library(ggplot2)
sel <- c("Poland","Estonia","Greece","United Kingdom","France","Germany",
         "Italy","Spain","Netherlands","Romania","Finland","Sweden")
df <- read_csv("../../data/sipri_milex.csv", show_col_types = FALSE) %>%
  filter(Country %in% sel, year >= 2000, year <= 2024, !is.na(gdp_share))
p <- ggplot(df, aes(year, gdp_share)) +
  geom_hline(yintercept = 2, linetype = "dashed", color = "#C0392B", linewidth = 0.4) +
  geom_area(fill = "#2B5C8F", alpha = 0.18) +
  geom_line(color = "#1F4E79", linewidth = 0.85) +
  facet_wrap(~Country, ncol = 4) +
  labs(title = "Gasto en defensa en 12 países europeos (2000–2024)",
       subtitle = "% del PIB · Referencia discontinua en el 2 %", x = NULL, y = "% PIB") +
  theme_minimal(base_size = 9.5) +
  theme(panel.grid.minor = element_blank(), strip.text = element_text(face = "bold"),
        plot.title = element_text(face = "bold", size = 12))"""
    ),
    # 21 - Step Chart
    dict(
        slug="21-escalonado-guerra-fria",
        title="Gasto militar de EE. UU. desde 1949: Guerra Fría y ciclos (Escalonado)",
        date="2026-07-19",
        cats='"Defensa", "Historia", "Escalonado"',
        w=7.5, h=4.8,
        fuente=F_SIPRI,
        nota="Serie histórica completa (1949–2024) del esfuerzo militar estadounidense como % del PIB con anotaciones de hitos clave.",
        code="""library(readr); library(dplyr); library(ggplot2)
df <- read_csv("../../data/sipri_milex.csv", show_col_types = FALSE) %>%
  filter(Country == "United States of America", !is.na(gdp_share))
hitos <- tibble(year = c(1953, 1968, 1985, 1991, 2010),
                y = c(13.8, 9.6, 6.7, 5.2, 5.1),
                lbl = c("Corea", "Vietnam", "Reagan", "Fin URSS", "Irak/Afgan."))
p <- ggplot(df, aes(year, gdp_share)) +
  geom_step(color = "#1B4F72", linewidth = 0.95) +
  geom_text(data = hitos, aes(year, y, label = lbl), size = 3, color = "#922B21", fontface = "bold") +
  labs(title = "Gasto militar de Estados Unidos (1949–2024)",
       subtitle = "Gráfico escalonado anual (% del PIB)", x = NULL, y = "% del PIB") +
  theme_minimal(base_size = 11) +
  theme(panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    # 22 - 100% Stacked Area Chart
    dict(
        slug="22-proporcion-gasto-regional",
        title="Peso relativo de cada región en el gasto militar global (Área 100 %)",
        date="2026-07-20",
        cats='"Defensa", "Series temporales", "Composición"',
        w=7.5, h=5,
        fuente=F_SIPRI,
        nota="Proporción anual (0 %–100 %) de cada región sobre el gasto militar mundial total entre 1988 y 2025.",
        code="""library(readr); library(dplyr); library(ggplot2); library(scales)
reg <- read_csv("../../data/sipri_regional.csv", show_col_types = FALSE) %>%
  mutate(Region = factor(Region, levels = c("Americas", "Asia & Oceania", "Europe", "Middle East", "Africa")))
pal <- c("Americas"="#2B5C8F", "Asia & Oceania"="#D97B29", "Europe"="#2E7D5B", "Middle East"="#B53838", "Africa"="#7A6A9B")
p <- ggplot(reg, aes(year, usd_bn, fill = Region)) +
  geom_area(position = "fill", color = "white", linewidth = 0.25, alpha = 0.9) +
  scale_fill_manual(values = pal, name = NULL) +
  scale_y_continuous(labels = percent) +
  labs(title = "Cuota regional del gasto militar mundial (1988–2025)",
       subtitle = "Desplazamiento del peso relativo hacia Asia y Oceanía", x = NULL, y = NULL) +
  theme_minimal(base_size = 11) +
  theme(legend.position = "bottom", panel.grid.minor = element_blank(),
        plot.title = element_text(face = "bold"))"""
    ),
    # 23 - Overlapping Density Plot
    dict(
        slug="23-densidad-comparada-otan",
        title="Desplazamiento de la distribución OTAN: 2014 vs. 2024 (Densidad)",
        date="2026-07-21",
        cats='"Defensa", "OTAN", "Densidad"',
        w=7.5, h=4.8,
        fuente=F_SIPRI,
        nota="Curvas de densidad kernel del % PIB en defensa de los miembros de la OTAN comparando 2014 y 2024.",
        code="""library(readr); library(dplyr); library(ggplot2)
otan <- c("United States of America","Poland","Estonia","Latvia","Lithuania","Greece","United Kingdom",
          "Finland","Denmark","Romania","Hungary","Germany","France","Norway","Netherlands",
          "Czechia","Slovakia","Bulgaria","Italy","Spain","Portugal","Belgium","Canada","Türkiye","Croatia","Albania","Slovenia")
df <- read_csv("../../data/sipri_milex.csv", show_col_types = FALSE) %>%
  filter(Country %in% otan, year %in% c(2014, 2024), !is.na(gdp_share))
p <- ggplot(df, aes(gdp_share, fill = factor(year), color = factor(year))) +
  geom_vline(xintercept = 2, linetype = "dashed", color = "grey35") +
  geom_density(alpha = 0.38, linewidth = 0.9) +
  scale_fill_manual(values = c("2014"="#95A5A6", "2024"="#1F618D"), name = "Año") +
  scale_color_manual(values = c("2014"="#566573", "2024"="#154360"), name = "Año") +
  labs(title = "Distribución del esfuerzo militar en la OTAN: 2014 vs. 2024",
       subtitle = "Línea vertical: umbral del 2 % del PIB", x = "% del PIB", y = "Densidad") +
  theme_minimal(base_size = 11) +
  theme(legend.position = "top", panel.grid.minor = element_blank(),
        plot.title = element_text(face = "bold"))"""
    ),
    # 24 - Circular Barplot (coord_polar)
    dict(
        slug="24-circular-barras-percapita",
        title="Gasto militar per cápita en la OTAN (Barras circulares)",
        date="2026-07-22",
        cats='"Defensa", "OTAN", "Circular"',
        w=7, h=7,
        fuente=F_SIPRI,
        nota="Gasto militar per cápita en 2024 para 18 aliados de la OTAN proyectado en coordenadas polares.",
        code="""library(readr); library(dplyr); library(ggplot2); library(forcats)
otan <- c("United States of America","Norway","Denmark","Finland","United Kingdom","Poland","Estonia",
          "Netherlands","Germany","France","Lithuania","Latvia","Sweden","Greece","Italy","Canada","Spain","Portugal")
df <- read_csv("../../data/sipri_milex.csv", show_col_types = FALSE) %>%
  filter(Country %in% otan, year == 2024, !is.na(per_capita)) %>%
  mutate(lbl = recode(Country, "United States of America"="EE. UU.", "United Kingdom"="R. Unido"),
         lbl = fct_reorder(lbl, per_capita))
p <- ggplot(df, aes(lbl, per_capita, fill = per_capita)) +
  geom_col(width = 0.78) +
  coord_polar(start = 0) +
  scale_fill_viridis_c(option = "D", direction = -1, name = "USD/hab.") +
  labs(title = "Gasto militar per cápita en la OTAN (2024)",
       subtitle = "Dólares por habitante en proyección polar", x = NULL, y = NULL) +
  theme_minimal(base_size = 10) +
  theme(axis.text.y = element_blank(), panel.grid.minor = element_blank(),
        plot.title = element_text(face = "bold", hjust = 0.5),
        plot.subtitle = element_text(hjust = 0.5))"""
    ),
    # 25 - Donut Chart
    dict(
        slug="25-donut-cuota-exportadores",
        title="Cuota de mercado de los grandes exportadores de armas (Anillo)",
        date="2026-07-23",
        cats='"Armas", "Composición", "Anillo"',
        w=6.8, h=5.5,
        fuente=F_ARMS,
        nota="Participación porcentual sobre el volumen TIV total de los principales flujos registrados entre 2014 y 2025.",
        code="""library(readr); library(dplyr); library(ggplot2)
df <- read_csv("../../data/flows_import-export-top_2014-2025.csv", show_col_types = FALSE) %>%
  mutate(grupo = ifelse(from %in% c("United States","Russia","France","China","Germany"), from, "Otros")) %>%
  group_by(grupo) %>% summarise(val = sum(value), .groups = "drop") %>%
  mutate(pct = 100 * val / sum(val),
         lbl = sprintf("%s\\n%.1f %%", grupo, pct))
pal <- c("United States"="#2B5C8F","Russia"="#AD3B3B","France"="#3B82A6","China"="#C97A2B","Germany"="#4A8A4A","Otros"="#95A5A6")
p <- ggplot(df, aes(x = 2, y = pct, fill = grupo)) +
  geom_col(color = "white", linewidth = 0.8) +
  coord_polar(theta = "y") +
  xlim(0.7, 2.5) +
  geom_text(aes(label = ifelse(pct >= 5, lbl, "")), position = position_stack(vjust = 0.5),
            color = "white", size = 3.1, fontface = "bold") +
  scale_fill_manual(values = pal, name = NULL) +
  labs(title = "Cuota de los grandes exportadores de armas (2014–2025)",
       subtitle = "Sobre flujos principales en millones TIV") +
  theme_void(base_size = 11) +
  theme(legend.position = "bottom", plot.title = element_text(face = "bold", hjust = 0.5),
        plot.subtitle = element_text(hjust = 0.5, margin = margin(b = 6)))"""
    ),
    # 26 - Waffle / Tile Grid Chart (Congreso 29-N)
    dict(
        slug="26-waffle-congreso-29n",
        title="Los 350 escaños del Congreso en cuadrícula (Waffle Chart · 29-N)",
        date="2026-07-24",
        cats='"Elecciones", "España 29-N", "Waffle"',
        w=8, h=4.8,
        fuente=F_29N,
        nota="Cada cuadrado representa exactamente 1 escaño del Congreso de los Diputados en una matriz de 35 columnas × 10 filas (350 escaños).",
        code="""library(readr); library(dplyr); library(ggplot2)
nac <- read_csv("../../data/elecciones_29n_nacional.csv", show_col_types = FALSE) %>%
  filter(escanos > 0)
orden <- c("BILDU","FA","COMPROMIS","BNG","ADELANTE","ERC","PSOE","PNV","JUNTS","CC","UPN","PP","VOX")
nac <- nac %>% mutate(ord = match(fuerza, orden)) %>% arrange(ord)
cols <- setNames(nac$color, nac$nombre_corto)
seq_p <- rep(nac$nombre_corto, nac$escanos)
grid <- tibble(idx = 0:349, x = idx %/% 10, y = idx %% 10,
               partido = factor(seq_p, levels = nac$nombre_corto))
p <- ggplot(grid, aes(x, y, fill = partido)) +
  geom_tile(color = "white", linewidth = 0.6) +
  scale_fill_manual(values = cols, name = NULL) +
  coord_equal() +
  labs(title = "Congreso de los Diputados · 29-N 2026 (350 escaños)",
       subtitle = "Cada celda equivale a 1 escaño · Ordenados de izquierda a derecha") +
  theme_void(base_size = 10.5) +
  theme(legend.position = "bottom", plot.title = element_text(face = "bold", margin = margin(b = 4)),
        plot.subtitle = element_text(margin = margin(b = 8)))"""
    ),
    # 27 - Parliament Hemicycle (Congreso 29-N)
    dict(
        slug="27-hemiciclo-congreso-29n",
        title="Hemiciclo parlamentario de España (29-N 2026)",
        date="2026-07-25",
        cats='"Elecciones", "España 29-N", "Hemiciclo"',
        w=7.5, h=5,
        fuente=F_29N,
        nota="Proyección semicircular de los 350 escaños distribuidos en 10 arcos concéntricos proporcionales al radio.",
        code="""library(readr); library(dplyr); library(ggplot2)
nac <- read_csv("../../data/elecciones_29n_nacional.csv", show_col_types = FALSE) %>% filter(escanos > 0)
orden <- c("BILDU","FA","COMPROMIS","BNG","ADELANTE","ERC","PSOE","PNV","JUNTS","CC","UPN","PP","VOX")
nac <- nac %>% mutate(ord = match(fuerza, orden)) %>% arrange(ord)
cols <- setNames(nac$color, nac$nombre_corto)
radios <- seq(0.4, 1, length.out = 10)
n_fila <- floor(350 * radios / sum(radios))
falta <- 350 - sum(n_fila)
n_fila[(10 - falta + 1):10] <- n_fila[(10 - falta + 1):10] + 1
pts <- bind_rows(lapply(seq_along(radios), function(i) {
  ang <- seq(pi, 0, length.out = n_fila[i])
  tibble(ang = ang, r = radios[i], x = radios[i] * cos(ang), y = radios[i] * sin(ang))
})) %>% arrange(desc(ang), r)
pts$partido <- factor(rep(nac$nombre_corto, nac$escanos), levels = nac$nombre_corto)
p <- ggplot(pts, aes(x, y, color = partido)) +
  geom_point(size = 2.6) +
  annotate("text", x = 0, y = 0.08, label = "350", size = 7, fontface = "bold", color = "grey20") +
  annotate("text", x = 0, y = -0.02, label = "mayoría 176", size = 3.2, color = "grey45") +
  scale_color_manual(values = cols, name = NULL) +
  coord_equal() +
  labs(title = "Hemiciclo del Congreso · Elecciones generales 29-N 2026") +
  theme_void(base_size = 10.5) +
  theme(legend.position = "bottom", plot.title = element_text(face = "bold", hjust = 0.5, margin = margin(b = 8)))"""
    ),
    # 28 - Paired Gap Chart (Disproportionality 29-N)
    dict(
        slug="28-desproporcionalidad-29n",
        title="Prima y castigo de la Ley D'Hondt en el 29-N (% votos vs. % escaños)",
        date="2026-07-26",
        cats='"Elecciones", "España 29-N", "Mancuernas"',
        w=7.5, h=5.5,
        fuente=F_29N,
        nota="Diferencia entre el porcentaje de votos válidos estatales y el porcentaje de los 350 escaños obtenidos por cada candidatura.",
        code="""library(readr); library(dplyr); library(ggplot2); library(forcats)
df <- read_csv("../../data/elecciones_29n_nacional.csv", show_col_types = FALSE) %>%
  filter(pct_votos >= 0.4 | escanos > 0) %>%
  mutate(diff = pct_escanos - pct_votos,
         nombre_corto = fct_reorder(nombre_corto, diff))
p <- ggplot(df, aes(diff, nombre_corto, fill = diff > 0)) +
  geom_vline(xintercept = 0, color = "grey30") +
  geom_col(width = 0.7) +
  geom_text(aes(label = sprintf("%+.2f pp", diff), hjust = ifelse(diff >= 0, -0.12, 1.12)), size = 3) +
  scale_fill_manual(values = c("FALSE" = "#C0392B", "TRUE" = "#1E8449"),
                    labels = c("Infrarrepresentado", "Sobrerrepresentado"), name = NULL) +
  scale_x_continuous(expand = expansion(mult = c(0.18, 0.22))) +
  labs(title = "Desproporcionalidad del sistema electoral (29-N 2026)",
       subtitle = "Puntos porcentuales de diferencia: % escaños menos % votos válidos",
       x = "Diferencia (pp)", y = NULL) +
  theme_minimal(base_size = 10.5) +
  theme(legend.position = "top", panel.grid.major.y = element_blank(),
        panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    # 29 - Bar + Benchmark Line (Turnout by CCAA 29-N)
    dict(
        slug="29-participacion-ccaa-29n",
        title="Participación electoral por comunidad autónoma (29-N 2026)",
        date="2026-07-27",
        cats='"Elecciones", "España 29-N", "Barras"',
        w=7.5, h=5.8,
        fuente=F_29N,
        nota="Porcentaje de votantes sobre el censo de residentes por comunidad autónoma (sin voto CERA). Línea discontinua: media estatal.",
        code="""library(readr); library(dplyr); library(ggplot2); library(forcats)
prov <- read_csv("../../data/elecciones_29n_provincias.csv", show_col_types = FALSE) %>%
  distinct(slug, ccaa, votantes, censo) %>% filter(!is.na(votantes), !is.na(censo))
ccaa <- prov %>% group_by(ccaa) %>%
  summarise(part = 100 * sum(votantes) / sum(censo), .groups = "drop") %>%
  mutate(ccaa = fct_reorder(ccaa, part))
media <- 100 * sum(prov$votantes) / sum(prov$censo)
p <- ggplot(ccaa, aes(part, ccaa, fill = part >= media)) +
  geom_col(width = 0.72) +
  geom_vline(xintercept = media, linetype = "dashed", color = "#922B21", linewidth = 0.7) +
  geom_text(aes(label = sprintf("%.1f %%", part)), hjust = -0.15, size = 3) +
  scale_fill_manual(values = c("FALSE" = "#95A5A6", "TRUE" = "#2B5C8F")) +
  scale_x_continuous(limits = c(0, 95)) +
  labs(title = "Participación por comunidad autónoma (29-N 2026)",
       subtitle = sprintf("Línea roja: media estatal (%.1f %%)", media),
       x = "Participación (%)", y = NULL) +
  theme_minimal(base_size = 10.5) +
  theme(legend.position = "none", panel.grid.major.y = element_blank(),
        panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    # 30 - Mirrored / Pyramid Chart (Blocs by CCAA 29-N)
    dict(
        slug="30-bloques-ccaa-29n",
        title="Peso electoral de bloques por comunidad autónoma (Pirámide · 29-N)",
        date="2026-07-28",
        cats='"Elecciones", "España 29-N", "Pirámide"',
        w=7.8, h=6,
        fuente=F_29N,
        nota="Porcentaje de voto válido agregado en dos grandes bloques (PSOE + izquierda estatal/autonómica frente a PP + Vox + UPN + SALF) en cada territorio.",
        code="""library(readr); library(dplyr); library(tidyr); library(ggplot2); library(forcats)
df <- read_csv("../../data/elecciones_29n_provincias.csv", show_col_types = FALSE) %>%
  mutate(bloque = case_when(
    fuerza %in% c("PP","VOX","UPN","SALF") ~ "Derecha",
    fuerza %in% c("PSOE","FA","PODEMOS","COMPROMIS","ADELANTE","NCBC","BILDU","ERC","BNG") ~ "Izquierda y plurinacional",
    TRUE ~ "Otros"
  )) %>%
  group_by(ccaa, bloque) %>% summarise(v = sum(votos), .groups = "drop") %>%
  group_by(ccaa) %>% mutate(pct = 100 * v / sum(v)) %>% ungroup() %>%
  filter(bloque != "Otros") %>%
  mutate(val = ifelse(bloque == "Izquierda y plurinacional", -pct, pct))
ord <- df %>% filter(bloque == "Derecha") %>% arrange(pct) %>% pull(ccaa)
df <- df %>% mutate(ccaa = factor(ccaa, levels = ord))
p <- ggplot(df, aes(val, ccaa, fill = bloque)) +
  geom_col(width = 0.72) +
  geom_vline(xintercept = 0, color = "grey25") +
  scale_x_continuous(labels = function(x) paste0(abs(x), " %")) +
  scale_fill_manual(values = c("Izquierda y plurinacional" = "#C0392B", "Derecha" = "#1F618D"), name = NULL) +
  labs(title = "Equilibrio de bloques por comunidad autónoma (29-N 2026)",
       subtitle = "Porcentaje sobre votos a candidaturas", x = NULL, y = NULL) +
  theme_minimal(base_size = 10.5) +
  theme(legend.position = "top", panel.grid.major.y = element_blank(),
        panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    # 31 - Log-Scale Scatter (Votes per seat vs Magnitude 29-N)
    dict(
        slug="31-coste-escano-circunscripcion",
        title="Coste en votos de cada escaño según tamaño provincial (Escala log)",
        date="2026-07-29",
        cats='"Elecciones", "España 29-N", "Dispersión"',
        w=7.5, h=5.2,
        fuente=F_29N,
        nota="Votos válidos totales divididos por el número de escaños asignados en cada una de las 52 circunscripciones (eje X logarítmico).",
        code="""library(readr); library(dplyr); library(ggplot2); library(ggrepel); library(scales)
prov <- read_csv("../../data/elecciones_29n_provincias.csv", show_col_types = FALSE) %>%
  distinct(slug, provincia, escanos_prov, validos) %>%
  mutate(votos_por_esc = validos / escanos_prov)
dest <- prov %>% filter(provincia %in% c("Madrid","Barcelona","Valencia/València","Sevilla","Soria","Teruel","Ceuta","Melilla","Ávila","Segovia","Bizkaia"))
p <- ggplot(prov, aes(escanos_prov, votos_por_esc)) +
  geom_smooth(method = "loess", se = FALSE, color = "#C0392B", linewidth = 0.8) +
  geom_point(color = "#1F4E79", alpha = 0.75, size = 2.6) +
  geom_text_repel(data = dest, aes(label = provincia), size = 3) +
  scale_x_log10(breaks = c(1, 2, 3, 5, 10, 20, 37)) +
  scale_y_continuous(labels = label_number(big.mark = ".")) +
  labs(title = "Votos necesarios por escaño según magnitud provincial (29-N)",
       subtitle = "Las circunscripciones pequeñas están sobrerrepresentadas por el mínimo constitucional",
       x = "Escaños asignados a la provincia (escala log)", y = "Votos válidos por escaño") +
  theme_minimal(base_size = 10.5) +
  theme(panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    # 32 - Boxplot + Jitter (Provincial Vote Dispersion 29-N)
    dict(
        slug="32-boxplot-voto-provincial-29n",
        title="Variabilidad provincial del voto a los grandes partidos (Boxplot + Jitter)",
        date="2026-07-30",
        cats='"Elecciones", "España 29-N", "Boxplot"',
        w=7.5, h=5,
        fuente=F_29N,
        nota="Cada punto es una provincia donde concurrió el partido en el 29-N 2026; la caja muestra mediana y rango intercuartílico.",
        code="""library(readr); library(dplyr); library(ggplot2)
df <- read_csv("../../data/elecciones_29n_provincias.csv", show_col_types = FALSE) %>%
  filter(fuerza %in% c("PP","PSOE","VOX","FA","SALF")) %>%
  mutate(pct = 100 * votos / validos,
         nombre_corto = factor(nombre_corto, levels = c("PP","PSOE","Vox","Frente Amplio","SALF")))
cols <- c("PP"="#1d84ce","PSOE"="#e30613","Vox"="#5ac035","Frente Amplio"="#c2185b","SALF"="#7a4b2a")
set.seed(42)
p <- ggplot(df, aes(nombre_corto, pct, color = nombre_corto, fill = nombre_corto)) +
  geom_boxplot(alpha = 0.22, outlier.shape = NA, width = 0.5) +
  geom_jitter(width = 0.16, alpha = 0.7, size = 1.8) +
  scale_color_manual(values = cols) +
  scale_fill_manual(values = cols) +
  labs(title = "Dispersión provincial del voto estatal (29-N 2026)",
       subtitle = "Cada punto representa una circunscripción", x = NULL, y = "% de voto válido") +
  theme_minimal(base_size = 11) +
  theme(legend.position = "none", panel.grid.minor = element_blank(),
        plot.title = element_text(face = "bold"))"""
    ),
    # 33 - Hexbin Plot (hexbin)
    dict(
        slug="33-hexbin-gasto-historico",
        title="Densidad histórica PIB vs. gasto público militar (Hexbin · 1988–2024)",
        date="2026-07-31",
        cats='"Defensa", "Historia", "Hexbin"',
        w=7.5, h=5.2,
        fuente=F_SIPRI,
        nota="Más de 4.500 observaciones país-año (1988–2024) agrupadas en celdas hexagonales para visualizar la concentración sin solapamiento.",
        code="""library(readr); library(dplyr); library(ggplot2)
df <- read_csv("../../data/sipri_milex.csv", show_col_types = FALSE) %>%
  filter(year >= 1988, year <= 2024, !is.na(gdp_share), !is.na(govt_share),
         gdp_share <= 8, govt_share <= 25)
p <- ggplot(df, aes(gdp_share, govt_share)) +
  geom_hex(bins = 28) +
  scale_fill_viridis_c(option = "inferno", direction = -1, name = "País-año") +
  labs(title = "Concentración histórica del esfuerzo militar (1988–2024)",
       subtitle = "Mapa de densidad hexagonal (% PIB frente a % gasto público)",
       x = "% del PIB", y = "% del gasto público") +
  theme_minimal(base_size = 11) +
  theme(panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    # 34 - ECDF Plot
    dict(
        slug="34-ecdf-gasto-defensa",
        title="Distribución acumulada del gasto en defensa: 2014 vs. 2024 (ECDF)",
        date="2026-08-01",
        cats='"Defensa", "Distribución", "ECDF"',
        w=7.5, h=4.8,
        fuente=F_SIPRI,
        nota="Función de distribución empírica acumulada: permite leer qué proporción de países del mundo gasta por debajo de cualquier umbral del PIB.",
        code="""library(readr); library(dplyr); library(ggplot2); library(scales)
df <- read_csv("../../data/sipri_milex.csv", show_col_types = FALSE) %>%
  filter(year %in% c(2014, 2024), !is.na(gdp_share), gdp_share <= 6)
p <- ggplot(df, aes(gdp_share, color = factor(year))) +
  geom_vline(xintercept = 2, linetype = "dashed", color = "grey45") +
  stat_ecdf(linewidth = 1.1) +
  scale_y_continuous(labels = percent) +
  scale_color_manual(values = c("2014" = "#7F8C8D", "2024" = "#B53838"), name = "Año") +
  labs(title = "Proporción acumulada de países según gasto en defensa",
       subtitle = "Función empírica acumulada (ECDF, 2014 vs. 2024)",
       x = "% del PIB", y = "% acumulado de países") +
  theme_minimal(base_size = 11) +
  theme(legend.position = "top", panel.grid.minor = element_blank(),
        plot.title = element_text(face = "bold"))"""
    ),
    # 35 - Bump Chart (Ranking evolution)
    dict(
        slug="35-bump-chart-potencias",
        title="Cambios en el Top 10 mundial de gasto militar (Bump Chart)",
        date="2026-08-02",
        cats='"Defensa", "Ranking", "Bump Chart"',
        w=8, h=5.5,
        fuente=F_SIPRI,
        nota="Posición anual (del 1 al 10) de las diez mayores potencias por gasto militar en años clave entre 1995 y 2024.",
        code="""library(readr); library(dplyr); library(ggplot2)
anos <- c(1995, 2000, 2005, 2010, 2015, 2020, 2024)
df <- read_csv("../../data/sipri_milex.csv", show_col_types = FALSE) %>%
  filter(year %in% anos, !is.na(const_usd_m)) %>%
  group_by(year) %>% mutate(rk = min_rank(desc(const_usd_m))) %>% ungroup()
top24 <- df %>% filter(year == 2024, rk <= 10) %>% pull(Country)
sub <- df %>% filter(Country %in% top24) %>%
  mutate(lbl = recode(Country, "United States of America"="EE. UU.", "United Kingdom"="R. Unido", "Saudi Arabia"="Arabia Saudí"))
p <- ggplot(sub, aes(factor(year), rk, group = lbl, color = lbl)) +
  geom_line(linewidth = 1.2) +
  geom_point(size = 3) +
  geom_text(data = filter(sub, year == 2024), aes(label = paste0(" ", lbl)), hjust = 0, size = 3.1) +
  scale_y_reverse(breaks = 1:15) +
  scale_x_discrete(expand = expansion(mult = c(0.05, 0.25))) +
  labs(title = "Evolución del ranking de gasto militar (1995–2024)",
       subtitle = "Trayectoria de los 10 mayores presupuestos de 2024", x = NULL, y = "Posición mundial") +
  theme_minimal(base_size = 10.5) +
  theme(legend.position = "none", panel.grid.minor = element_blank(),
        plot.title = element_text(face = "bold"))"""
    ),
    # 36 - Waterfall Chart
    dict(
        slug="36-cascada-variacion-otan",
        title="Contribución al aumento del gasto OTAN 2014–2024 (Cascada)",
        date="2026-08-03",
        cats='"Defensa", "OTAN", "Cascada"',
        w=7.8, h=5,
        fuente=F_SIPRI,
        nota="Descomposición del incremento del gasto militar real de la OTAN entre 2014 y 2024 en miles de millones de USD constantes de 2024.",
        code="""library(readr); library(dplyr); library(tidyr); library(ggplot2)
otan <- c("United States of America","United Kingdom","France","Germany","Italy","Spain","Poland",
          "Netherlands","Belgium","Portugal","Norway","Denmark","Greece","Türkiye","Romania",
          "Hungary","Czechia","Slovakia","Bulgaria","Croatia","Albania","Montenegro",
          "North Macedonia","Latvia","Lithuania","Estonia","Luxembourg","Slovenia","Canada","Finland","Sweden")
df <- read_csv("../../data/sipri_milex.csv", show_col_types = FALSE) %>%
  filter(Country %in% otan, year %in% c(2014, 2024), !is.na(const_usd_m)) %>%
  select(Country, year, const_usd_m) %>%
  pivot_wider(names_from = year, values_from = const_usd_m, names_prefix = "y") %>%
  filter(!is.na(y2014), !is.na(y2024)) %>%
  mutate(d = (y2024 - y2014) / 1000)
top5 <- df %>% slice_max(d, n = 5) %>%
  mutate(cat = recode(Country, "United States of America"="EE. UU.", "United Kingdom"="R. Unido")) %>%
  select(cat, d)
resto <- tibble(cat = "Resto OTAN", d = sum(df$d) - sum(top5$d))
base14 <- sum(df$y2014) / 1000; tot24 <- sum(df$y2024) / 1000
wf <- bind_rows(tibble(cat = "OTAN 2014", d = base14, tipo = "Total"),
                bind_rows(top5, resto) %>% mutate(tipo = "Aumento"),
                tibble(cat = "OTAN 2024", d = tot24, tipo = "Total")) %>%
  mutate(id = row_number(),
         ymin = ifelse(tipo == "Total", 0, lag(cumsum(ifelse(tipo == "Total", d, d)), default = 0)),
         ymax = ifelse(tipo == "Total", d, ymin + d))
wf$ymin[2:7] <- base14 + c(0, head(cumsum(wf$d[2:7]), -1))
wf$ymax[2:7] <- base14 + cumsum(wf$d[2:7])
wf$cat <- factor(wf$cat, levels = wf$cat)
p <- ggplot(wf) +
  geom_rect(aes(xmin = id - 0.36, xmax = id + 0.36, ymin = ymin, ymax = ymax, fill = tipo)) +
  geom_text(aes(x = id, y = ymax + 35, label = ifelse(tipo == "Total", sprintf("%.0f B$", d), sprintf("+%.0f", d))), size = 3.1) +
  scale_x_continuous(breaks = wf$id, labels = wf$cat) +
  scale_fill_manual(values = c("Total" = "#1F4E79", "Aumento" = "#2E8B57"), name = NULL) +
  labs(title = "Quién explica el aumento del gasto de la OTAN (2014–2024)",
       subtitle = "Miles de millones de USD constantes de 2024", x = NULL, y = "Miles de millones USD") +
  theme_minimal(base_size = 10.5) +
  theme(legend.position = "none", panel.grid.minor = element_blank(),
        axis.text.x = element_text(angle = 20, hjust = 1), plot.title = element_text(face = "bold"))"""
    ),
    # 37 - Radar / Polar Polygon Chart
    dict(
        slug="37-radar-perfil-defensa",
        title="Perfil comparado de 5 aliados en 4 indicadores militares (Radar)",
        date="2026-08-04",
        cats='"Defensa", "OTAN", "Radar"',
        w=7.5, h=6,
        fuente=F_SIPRI,
        nota="Cuatro dimensiones normalizadas de 0 a 100 entre los cinco países comparados (2024): % PIB, % gasto público, gasto per cápita y volumen total.",
        code="""library(readr); library(dplyr); library(tidyr); library(ggplot2)
sel <- c("United States of America","Poland","France","Germany","Spain")
df <- read_csv("../../data/sipri_milex.csv", show_col_types = FALSE) %>%
  filter(year == 2024, Country %in% sel) %>%
  mutate(Pais = recode(Country, "United States of America"="EE. UU.")) %>%
  transmute(Pais,
            `% PIB` = 100 * gdp_share / max(gdp_share),
            `% Gasto púb.` = 100 * govt_share / max(govt_share),
            `Per cápita` = 100 * per_capita / max(per_capita),
            `Volumen total` = 100 * const_usd_m / max(const_usd_m)) %>%
  pivot_longer(-Pais, names_to = "ind", values_to = "val")
# Cerrar polígono
df_close <- bind_rows(df, df %>% group_by(Pais) %>% slice(1))
pal <- c("EE. UU."="#1F4E79","Poland"="#B53838","France"="#2E7D5B","Germany"="#D97B29","Spain"="#8E44AD")
p <- ggplot(df_close, aes(ind, val, group = Pais, color = Pais, fill = Pais)) +
  geom_polygon(alpha = 0.14, linewidth = 0.9) +
  geom_point(size = 2) +
  coord_polar() +
  scale_color_manual(values = pal, name = NULL) +
  scale_fill_manual(values = pal, name = NULL) +
  scale_y_continuous(limits = c(0, 105), breaks = c(25, 50, 75, 100)) +
  labs(title = "Perfil militar comparado en 4 dimensiones (2024)",
       subtitle = "Valores normalizados de 0 a 100 respecto al máximo del grupo", x = NULL, y = NULL) +
  theme_minimal(base_size = 10.5) +
  theme(legend.position = "bottom", axis.text.y = element_blank(),
        plot.title = element_text(face = "bold", hjust = 0.5),
        plot.subtitle = element_text(hjust = 0.5))"""
    ),
    # 38 - Correlation Matrix Heatmap (29-N)
    dict(
        slug="38-correlacion-indicadores-29n",
        title="Correlación provincial entre participación y voto a partidos (Matriz · 29-N)",
        date="2026-08-05",
        cats='"Elecciones", "España 29-N", "Correlación"',
        w=7, h=6,
        fuente=F_29N,
        nota="Coeficiente de correlación de Pearson entre variables electorales calculado sobre las 52 provincias del 29-N 2026.",
        code="""library(readr); library(dplyr); library(tidyr); library(ggplot2)
raw <- read_csv("../../data/elecciones_29n_provincias.csv", show_col_types = FALSE)
base <- raw %>% distinct(slug, validos, blanco, nulos, votantes, censo) %>%
  mutate(Participación = 100 * votantes / censo,
         Blanco = 100 * blanco / validos,
         Nulo = 100 * nulos / (validos + nulos))
part <- raw %>% filter(fuerza %in% c("PP","PSOE","VOX","FA","SALF")) %>%
  mutate(pct = 100 * votos / validos) %>%
  select(slug, nombre_corto, pct) %>%
  pivot_wider(names_from = nombre_corto, values_from = pct, values_fill = 0)
mat <- inner_join(base %>% select(slug, Participación, Blanco, Nulo), part, by = "slug") %>%
  select(-slug) %>% cor(use = "pairwise.complete.obs")
cor_df <- as.data.frame(as.table(mat)) %>% rename(x = Var1, y = Var2, r = Freq)
p <- ggplot(cor_df, aes(x, y, fill = r)) +
  geom_tile(color = "white", linewidth = 0.6) +
  geom_text(aes(label = sprintf("%.2f", r)), size = 3, color = ifelse(abs(cor_df$r) > 0.55, "white", "grey20")) +
  scale_fill_gradient2(low = "#B53838", mid = "#F7F7F7", high = "#1F4E79", midpoint = 0, limits = c(-1, 1), name = "r") +
  coord_equal() +
  labs(title = "Correlación entre indicadores electorales por provincia (29-N)",
       subtitle = "Correlación de Pearson (n = 52 circunscripciones)", x = NULL, y = NULL) +
  theme_minimal(base_size = 10) +
  theme(axis.text.x = element_text(angle = 35, hjust = 1), panel.grid = element_blank(),
        plot.title = element_text(face = "bold"))"""
    ),
]

for c in CHARTS:
    d = ENTRIES / c["slug"]
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.qmd").write_text(HEADER.format(**c), encoding="utf-8")

print(f"Generadas {len(CHARTS)} entradas en {ENTRIES}")
