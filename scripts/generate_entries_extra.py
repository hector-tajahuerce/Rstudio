"""Genera 50 nuevas entradas variadas (entries/39-* a entries/88-*) sobre desarrollo global,
economía, finanzas, clima, ciencia, ecología, sociedad, salud y transporte."""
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

F_GAP = "Gapminder Foundation (paquete `gapminder` en R, 1952–2007)."
F_PEN = "Palmer Station Antarctica LTER / Gorman et al. (paquete `palmerpenguins` en R)."
F_DS  = "Conjunto de datos público integrado en el paquete base `datasets` de R."
F_GG  = "Conjunto de datos público integrado en el paquete `ggplot2` de R."

CHARTS = [
    # --- DESARROLLO GLOBAL (39-48) ---
    dict(
        slug="39-curva-preston-gapminder",
        title="Curva de Preston: renta per cápita y esperanza de vida en 2007 (Burbujas)",
        date="2026-08-06", cats='"Desarrollo global", "Demografía", "Burbujas"', w=7.5, h=5.2,
        fuente=F_GAP, nota="Relación logarítmica entre PIB per cápita y esperanza de vida al nacer en 142 países (2007). Tamaño proporcional a la población.",
        code="""library(gapminder); library(dplyr); library(ggplot2); library(ggrepel); library(scales)
df <- gapminder %>% filter(year == 2007)
dest <- df %>% filter(country %in% c("Spain","United States","China","India","Japan","Brazil","Nigeria","South Africa","Norway","Afghanistan"))
p <- ggplot(df, aes(gdpPercap, lifeExp, size = pop, color = continent)) +
  geom_point(alpha = 0.72) +
  geom_text_repel(data = dest, aes(label = country), size = 3, color = "grey15", show.legend = FALSE) +
  scale_x_log10(labels = label_dollar()) +
  scale_size_area(max_size = 16, guide = "none") +
  scale_color_brewer(palette = "Set1", name = NULL) +
  labs(title = "Renta per cápita y esperanza de vida (2007)",
       subtitle = "142 países · Tamaño de burbuja proporcional a la población",
       x = "PIB per cápita (USD, escala log)", y = "Esperanza de vida (años)") +
  theme_minimal(base_size = 11) +
  theme(legend.position = "top", panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="40-salto-esperanza-vida-continentes",
        title="Ganancia en esperanza de vida por continente: 1952 vs. 2007 (Mancuernas)",
        date="2026-08-07", cats='"Desarrollo global", "Demografía", "Mancuernas"', w=7.5, h=4.8,
        fuente=F_GAP, nota="Media ponderada por población de la esperanza de vida al nacer en cada continente en 1952 y 2007.",
        code="""library(gapminder); library(dplyr); library(tidyr); library(ggplot2); library(forcats)
df <- gapminder %>% filter(year %in% c(1952, 2007)) %>%
  group_by(continent, year) %>% summarise(le = weighted.mean(lifeExp, pop), .groups = "drop") %>%
  pivot_wider(names_from = year, values_from = le, names_prefix = "y") %>%
  mutate(continent = fct_reorder(continent, y2007))
p <- ggplot(df) +
  geom_segment(aes(x = y1952, xend = y2007, y = continent, yend = continent), color = "grey70", linewidth = 2) +
  geom_point(aes(y1952, continent, color = "1952"), size = 4) +
  geom_point(aes(y2007, continent, color = "2007"), size = 4.4) +
  geom_text(aes(x = y2007 + 1.4, y = continent, label = sprintf("+%.1f años", y2007 - y1952)), hjust = 0, size = 3.2) +
  scale_color_manual(values = c("1952" = "#95A5A6", "2007" = "#1F618D"), name = NULL) +
  scale_x_continuous(limits = c(35, 90)) +
  labs(title = "Salto en esperanza de vida por continente (1952–2007)",
       subtitle = "Media ponderada por población", x = "Años de esperanza de vida", y = NULL) +
  theme_minimal(base_size = 11) +
  theme(legend.position = "top", panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="41-trayectorias-desarrollo-conectado",
        title="Trayectorias de desarrollo: PIB y longevidad 1952–2007 (Dispersión conectada)",
        date="2026-08-08", cats='"Desarrollo global", "Economía", "Dispersión"', w=7.5, h=5.2,
        fuente=F_GAP, nota="Evolución conjunta quinquenal de PIB per cápita y esperanza de vida en cinco países con trayectorias contrastadas.",
        code="""library(gapminder); library(dplyr); library(ggplot2); library(scales)
sel <- c("Spain","China","Korea, Rep.","Brazil","Nigeria")
df <- gapminder %>% filter(country %in% sel) %>% arrange(country, year)
fin <- df %>% group_by(country) %>% slice_max(year, n = 1)
p <- ggplot(df, aes(gdpPercap, lifeExp, color = country)) +
  geom_path(linewidth = 1, arrow = arrow(length = unit(0.18, "cm"), type = "closed")) +
  geom_point(size = 1.6) +
  geom_text(data = fin, aes(label = paste0(" ", country)), hjust = 0, size = 3.2) +
  scale_x_log10(labels = label_dollar(), expand = expansion(mult = c(0.05, 0.22))) +
  scale_color_brewer(palette = "Dark2") +
  labs(title = "Cinco trayectorias de desarrollo (1952–2007)",
       subtitle = "Cada segmento une observaciones cada 5 años",
       x = "PIB per cápita (USD, escala log)", y = "Esperanza de vida (años)") +
  theme_minimal(base_size = 11) +
  theme(legend.position = "none", panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="42-distribucion-longevidad-ridgeline",
        title="Convergencia mundial en esperanza de vida 1952–2007 (Ridgeline)",
        date="2026-08-09", cats='"Desarrollo global", "Distribución", "Ridgeline"', w=7.5, h=5.5,
        fuente=F_GAP, nota="Distribución entre los 142 países de Gapminder cada década entre 1952 y 2007.",
        code="""library(gapminder); library(dplyr); library(ggplot2); library(ggridges)
df <- gapminder %>% filter(year %in% c(1952, 1962, 1972, 1982, 1992, 2002, 2007))
p <- ggplot(df, aes(lifeExp, factor(year), fill = after_stat(x))) +
  geom_density_ridges_gradient(scale = 2, color = "white", linewidth = 0.4) +
  scale_fill_viridis_c(option = "D") +
  labs(title = "Distribución mundial de la esperanza de vida (1952–2007)",
       subtitle = "Desplazamiento progresivo hacia edades más altas", x = "Esperanza de vida (años)", y = NULL) +
  theme_minimal(base_size = 11) +
  theme(legend.position = "none", panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="43-poblacion-mundial-area-apilada",
        title="Crecimiento de la población mundial por continente 1952–2007 (Área apilada)",
        date="2026-08-10", cats='"Desarrollo global", "Demografía", "Área apilada"', w=7.5, h=5,
        fuente=F_GAP, nota="Población agregada (en miles de millones de habitantes) de los 142 países incluidos en Gapminder.",
        code="""library(gapminder); library(dplyr); library(ggplot2)
df <- gapminder %>% group_by(year, continent) %>% summarise(pop_bn = sum(as.numeric(pop)) / 1e9, .groups = "drop")
p <- ggplot(df, aes(year, pop_bn, fill = continent)) +
  geom_area(alpha = 0.9, color = "white", linewidth = 0.25) +
  scale_fill_brewer(palette = "Set2", name = NULL) +
  labs(title = "Población mundial por continente (1952–2007)",
       subtitle = "Miles de millones de habitantes", x = NULL, y = "Miles de millones") +
  theme_minimal(base_size = 11) +
  theme(legend.position = "bottom", panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="44-mayores-avances-longevidad-lollipop",
        title="Países que más ganaron en esperanza de vida 1952–2007 (Lollipop)",
        date="2026-08-11", cats='"Desarrollo global", "Ranking", "Lollipop"', w=7.5, h=5.5,
        fuente=F_GAP, nota="Top 15 países con mayor incremento absoluto en años de esperanza de vida al nacer entre 1952 y 2007.",
        code="""library(gapminder); library(dplyr); library(tidyr); library(ggplot2); library(forcats)
df <- gapminder %>% filter(year %in% c(1952, 2007)) %>% select(country, year, lifeExp) %>%
  pivot_wider(names_from = year, values_from = lifeExp, names_prefix = "y") %>%
  mutate(gan = y2007 - y1952) %>% slice_max(gan, n = 15) %>%
  mutate(country = fct_reorder(country, gan))
p <- ggplot(df, aes(gan, country)) +
  geom_segment(aes(x = 0, xend = gan, yend = country), color = "grey75", linewidth = 0.9) +
  geom_point(color = "#1E8449", size = 3.4) +
  geom_text(aes(label = sprintf("+%.1f años", gan)), hjust = -0.18, size = 3) +
  scale_x_continuous(expand = expansion(mult = c(0, 0.2))) +
  labs(title = "Mayores ganancias en esperanza de vida (1952–2007)",
       subtitle = "Incremento absoluto en años de vida al nacer", x = "Años ganados", y = NULL) +
  theme_minimal(base_size = 10.5) +
  theme(panel.grid.major.y = element_blank(), panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="45-desigualdad-renta-continentes-violin",
        title="Dispersión de PIB per cápita dentro de cada continente (Violín + Jitter)",
        date="2026-08-12", cats='"Desarrollo global", "Economía", "Violín"', w=7.5, h=5,
        fuente=F_GAP, nota="Distribución del PIB per cápita (escala logarítmica) en 2007 entre países de cada continente.",
        code="""library(gapminder); library(dplyr); library(ggplot2); library(scales)
df <- gapminder %>% filter(year == 2007)
set.seed(7)
p <- ggplot(df, aes(continent, gdpPercap, fill = continent)) +
  geom_violin(alpha = 0.4, color = NA) +
  geom_jitter(width = 0.14, size = 1.8, alpha = 0.7, color = "grey25") +
  scale_y_log10(labels = label_dollar()) +
  scale_fill_brewer(palette = "Set2") +
  labs(title = "Desigualdad de renta entre países por continente (2007)",
       subtitle = "PIB per cápita en escala logarítmica", x = NULL, y = "PIB per cápita (USD)") +
  theme_minimal(base_size = 11) +
  theme(legend.position = "none", panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="46-mapa-esperanza-vida-2007",
        title="Mapa mundial de la esperanza de vida en 2007 (Coropletas)",
        date="2026-08-13", cats='"Desarrollo global", "Mapas", "Coropletas"', w=8, h=4.8,
        fuente=F_GAP, nota="Cartografía mundial cruzada con los datos de esperanza de vida de Gapminder para el año 2007.",
        code="""library(gapminder); library(dplyr); library(ggplot2); library(maps)
df <- gapminder %>% filter(year == 2007) %>%
  mutate(region = recode(as.character(country),
    "United States"="USA", "United Kingdom"="UK", "Korea, Rep."="South Korea",
    "Congo, Dem. Rep."="Democratic Republic of the Congo", "Congo, Rep."="Republic of Congo",
    "Cote d'Ivoire"="Ivory Coast", "Slovak Republic"="Slovakia", "Czech Republic"="Czech Republic"))
mundo <- map_data("world") %>% filter(region != "Antarctica") %>%
  left_join(df %>% select(region, lifeExp), by = "region")
p <- ggplot(mundo, aes(long, lat, group = group, fill = lifeExp)) +
  geom_polygon(color = "white", linewidth = 0.12) +
  coord_quickmap(ylim = c(-55, 80)) +
  scale_fill_viridis_c(option = "C", na.value = "grey90", name = "Años") +
  labs(title = "Esperanza de vida al nacer por país (2007)", subtitle = "Fuente: Gapminder · Gris: sin dato") +
  theme_void(base_size = 10.5) +
  theme(legend.position = "bottom", legend.key.width = unit(1.6, "cm"),
        plot.title = element_text(face = "bold", margin = margin(b = 4)),
        plot.subtitle = element_text(margin = margin(b = 8)))"""
    ),
    dict(
        slug="47-treemap-poblacion-mundial",
        title="Distribución de la población mundial por país en 2007 (Treemap)",
        date="2026-08-14", cats='"Desarrollo global", "Demografía", "Treemap"', w=7.5, h=5.5,
        fuente=F_GAP, nota="Superficie proporcional a la población total de los 25 países más poblados (2007), coloreados por continente.",
        code="""library(gapminder); library(dplyr); library(ggplot2); library(treemapify)
df <- gapminder %>% filter(year == 2007) %>% slice_max(pop, n = 25) %>%
  mutate(lbl = sprintf("%s\\n%.0f M", country, pop / 1e6))
p <- ggplot(df, aes(area = pop, fill = continent, label = lbl)) +
  geom_treemap(color = "white", linewidth = 1) +
  geom_treemap_text(color = "white", place = "centre", reflow = TRUE, min.size = 6) +
  scale_fill_brewer(palette = "Set2", name = NULL) +
  labs(title = "Los 25 países más poblados del mundo (2007)",
       subtitle = "Población en millones de habitantes") +
  theme_minimal(base_size = 11) +
  theme(legend.position = "bottom", plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="48-bump-pib-europa",
        title="Ranking de PIB per cápita en 8 países europeos 1952–2007 (Bump Chart)",
        date="2026-08-15", cats='"Desarrollo global", "Europa", "Bump Chart"', w=8, h=5.2,
        fuente=F_GAP, nota="Evolución de la posición relativa en PIB per cápita entre ocho economías europeas seleccionadas.",
        code="""library(gapminder); library(dplyr); library(ggplot2)
sel <- c("Norway","Switzerland","Ireland","Netherlands","Germany","France","United Kingdom","Spain")
df <- gapminder %>% filter(country %in% sel, year %in% c(1952, 1967, 1982, 1997, 2007)) %>%
  group_by(year) %>% mutate(rk = min_rank(desc(gdpPercap))) %>% ungroup()
p <- ggplot(df, aes(factor(year), rk, group = country, color = country == "Spain")) +
  geom_line(linewidth = 1.2) + geom_point(size = 3) +
  geom_text(data = filter(df, year == 2007), aes(label = paste0(" ", country)), hjust = 0, size = 3.2) +
  scale_y_reverse(breaks = 1:8) +
  scale_x_discrete(expand = expansion(mult = c(0.05, 0.25))) +
  scale_color_manual(values = c("FALSE" = "#5D6D7E", "TRUE" = "#C0392B")) +
  labs(title = "Ranking de PIB per cápita en Europa (1952–2007)",
       subtitle = "España destacada en rojo", x = NULL, y = "Posición") +
  theme_minimal(base_size = 11) +
  theme(legend.position = "none", panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),

    # --- ECONOMÍA Y FINANZAS (49-58) ---
    dict(
        slug="49-desempleo-eeuu-recesiones",
        title="Desempleo en EE. UU. (1967–2015) con periodos de recesión (Serie + bandas)",
        date="2026-08-16", cats='"Economía", "Series temporales", "Líneas"', w=7.8, h=4.8,
        fuente=F_GG, nota="Tasa mensual aproximada (desempleados / población total × 100) con sombreado de las principales recesiones históricas.",
        code="""library(ggplot2); library(dplyr)
df <- economics %>% mutate(tasa = 100 * unemploy / pop)
rec <- tibble(
  ini = as.Date(c("1973-11-01","1981-07-01","1990-07-01","2001-03-01","2007-12-01")),
  fin = as.Date(c("1975-03-01","1982-11-01","1991-03-01","2001-11-01","2009-06-01"))
)
p <- ggplot() +
  geom_rect(data = rec, aes(xmin = ini, xmax = fin, ymin = -Inf, ymax = Inf), fill = "#E6B0AA", alpha = 0.4) +
  geom_line(data = df, aes(date, tasa), color = "#1F4E79", linewidth = 0.85) +
  labs(title = "Desempleo en Estados Unidos y ciclos recesivos (1967–2015)",
       subtitle = "Desempleados sobre población total (%) · Bandas rojas: recesiones NBER", x = NULL, y = "%") +
  theme_minimal(base_size = 11) +
  theme(panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="50-ahorro-vs-duracion-desempleo",
        title="Tasa de ahorro personal y duración del desempleo en EE. UU. (Facetas)",
        date="2026-08-17", cats='"Economía", "Series temporales", "Pequeños múltiplos"', w=7.5, h=5.2,
        fuente=F_GG, nota="Dos indicadores macroeconómicos mensuales de `ggplot2::economics` presentados en paneles alineados temporalmente.",
        code="""library(ggplot2); library(dplyr); library(tidyr)
df <- economics %>% select(date, `Tasa de ahorro personal (%)` = psavert, `Duración mediana del desempleo (semanas)` = uempmed) %>%
  pivot_longer(-date, names_to = "ind", values_to = "val")
p <- ggplot(df, aes(date, val, fill = ind)) +
  geom_area(alpha = 0.3, color = "#1F4E79", linewidth = 0.7) +
  facet_wrap(~ind, ncol = 1, scales = "free_y") +
  scale_fill_manual(values = c("#2E86C1", "#C0392B")) +
  labs(title = "Ahorro de los hogares y duración del desempleo (1967–2015)",
       subtitle = "Series mensuales de Estados Unidos", x = NULL, y = NULL) +
  theme_minimal(base_size = 10.5) +
  theme(legend.position = "none", strip.text = element_text(face = "bold"),
        panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="51-bolsas-europeas-base100",
        title="Bolsas europeas 1991–1998: DAX, SMI, CAC y FTSE (Base 100)",
        date="2026-08-18", cats='"Economía", "Finanzas", "Líneas"', w=7.5, h=5,
        fuente=F_DS, nota="Precios de cierre diarios de los cuatro índices bursátiles europeos normalizados a base 100 en el primer día de la serie (`EuStockMarkets`).",
        code="""library(dplyr); library(tidyr); library(ggplot2)
m <- as.data.frame(EuStockMarkets) %>% mutate(t = as.numeric(time(EuStockMarkets))) %>%
  mutate(across(DAX:FTSE, ~ 100 * .x / first(.x))) %>%
  pivot_longer(DAX:FTSE, names_to = "indice", values_to = "base100")
p <- ggplot(m, aes(t, base100, color = indice)) +
  geom_hline(yintercept = 100, linetype = "dashed", color = "grey60") +
  geom_line(linewidth = 0.85) +
  scale_color_brewer(palette = "Dark2", name = "Índice") +
  labs(title = "Evolución comparada de cuatro bolsas europeas (1991–1998)",
       subtitle = "Índices normalizados a base 100 al inicio del periodo", x = NULL, y = "Base 100") +
  theme_minimal(base_size = 11) +
  theme(legend.position = "top", panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="52-rentabilidades-diarias-bolsas",
        title="Distribución de rentabilidades diarias bursátiles en Europa (Histograma)",
        date="2026-08-19", cats='"Economía", "Finanzas", "Distribución"', w=7.8, h=5.2,
        fuente=F_DS, nota="Variación porcentual diaria de cierre a cierre en DAX, SMI, CAC y FTSE (1991–1998), mostrando colas pesadas.",
        code="""library(dplyr); library(tidyr); library(ggplot2)
m <- as.data.frame(EuStockMarkets) %>%
  mutate(across(everything(), ~ 100 * (.x / lag(.x) - 1))) %>%
  slice(-1) %>% pivot_longer(everything(), names_to = "indice", values_to = "ret") %>%
  filter(abs(ret) <= 5)
p <- ggplot(m, aes(ret, fill = indice)) +
  geom_histogram(aes(y = after_stat(density)), bins = 45, alpha = 0.5, color = "white") +
  geom_density(color = "grey20", linewidth = 0.6) +
  facet_wrap(~indice, ncol = 2) +
  scale_fill_brewer(palette = "Set2") +
  labs(title = "Rentabilidades diarias de las bolsas europeas (1991–1998)",
       subtitle = "Histograma y densidad (acotado a ±5 %)", x = "Variación diaria (%)", y = "Densidad") +
  theme_minimal(base_size = 10.5) +
  theme(legend.position = "none", strip.text = element_text(face = "bold"),
        panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="53-estacionalidad-vivienda-texas",
        title="Estacionalidad de ventas de vivienda en Houston (Heatmap año × mes)",
        date="2026-08-20", cats='"Economía", "Vivienda", "Heatmap"', w=7.5, h=5,
        fuente=F_GG, nota="Número mensual de viviendas vendidas en el área metropolitana de Houston entre 2000 y 2015 (`ggplot2::txhousing`).",
        code="""library(ggplot2); library(dplyr)
df <- txhousing %>% filter(city == "Houston", !is.na(sales))
p <- ggplot(df, aes(factor(month), factor(year), fill = sales)) +
  geom_tile(color = "white", linewidth = 0.35) +
  scale_fill_viridis_c(option = "G", direction = -1, name = "Ventas") +
  labs(title = "Ciclo estacional de ventas de vivienda en Houston (2000–2015)",
       subtitle = "Picos recurrentes en primavera-verano y caída tras 2008", x = "Mes", y = "Año") +
  theme_minimal(base_size = 10.5) +
  theme(panel.grid = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="54-precios-vivienda-ciudades-texas",
        title="Precio mediano de la vivienda en 6 ciudades de Texas (Pequeños múltiplos)",
        date="2026-08-21", cats='"Economía", "Vivienda", "Pequeños múltiplos"', w=7.8, h=5,
        fuente=F_GG, nota="Evolución mensual del precio mediano de compraventa en USD (2000–2015) en seis áreas metropolitanas de Texas.",
        code="""library(ggplot2); library(dplyr); library(scales)
sel <- c("Austin","Dallas","Houston","San Antonio","Fort Worth","El Paso")
df <- txhousing %>% filter(city %in% sel, !is.na(median))
p <- ggplot(df, aes(date, median)) +
  geom_area(fill = "#2E86C1", alpha = 0.2) +
  geom_line(color = "#1B4F72", linewidth = 0.8) +
  facet_wrap(~city, ncol = 3) +
  scale_y_continuous(labels = label_dollar(scale = 1e-3, suffix = "k")) +
  labs(title = "Precio mediano de la vivienda en Texas (2000–2015)",
       subtitle = "Miles de dólares por operación", x = NULL, y = NULL) +
  theme_minimal(base_size = 10) +
  theme(strip.text = element_text(face = "bold"), panel.grid.minor = element_blank(),
        plot.title = element_text(face = "bold", size = 12))"""
    ),
    dict(
        slug="55-diamantes-quilates-precio-hexbin",
        title="Precio frente a quilates en 53.940 diamantes (Hexbin log-log)",
        date="2026-08-22", cats='"Economía", "Mercados", "Hexbin"', w=7.5, h=5.2,
        fuente=F_GG, nota="Densidad hexagonal sobre los 53.940 registros de `ggplot2::diamonds` en doble escala logarítmica.",
        code="""library(ggplot2); library(scales)
p <- ggplot(diamonds, aes(carat, price)) +
  geom_hex(bins = 36) +
  scale_x_log10() + scale_y_log10(labels = label_dollar()) +
  scale_fill_viridis_c(option = "C", direction = -1, name = "N") +
  labs(title = "Relación potencia entre peso y precio de diamantes",
       subtitle = "53.940 diamantes en celdas hexagonales (escala log-log)",
       x = "Quilates (log)", y = "Precio en USD (log)") +
  theme_minimal(base_size = 11) +
  theme(panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="56-ahorro-nacional-demografia",
        title="Tasa de ahorro nacional frente a renta disponible en 50 países (Dispersión)",
        date="2026-08-23", cats='"Economía", "Demografía", "Dispersión"', w=7.5, h=5.2,
        fuente=F_DS, nota="Hipótesis del ciclo vital (Modigliani): ahorro personal agregado (% renta disponible) frente a renta real per cápita en 50 países (`LifeCycleSavings`, 1960–1970).",
        code="""library(dplyr); library(ggplot2); library(ggrepel)
df <- LifeCycleSavings %>% tibble::rownames_to_column("pais")
dest <- df %>% filter(pais %in% c("Japan","Spain","United States","Sweden","France","Italy","India","Chile","Germany","United Kingdom"))
p <- ggplot(df, aes(dpi, sr, size = pop75)) +
  geom_smooth(method = "lm", se = FALSE, color = "#B53838", linetype = "dashed", linewidth = 0.7) +
  geom_point(color = "#1F618D", alpha = 0.7) +
  geom_text_repel(data = dest, aes(label = pais), size = 3, show.legend = FALSE) +
  scale_size_continuous(name = "% >75 años", range = c(1.8, 6.5)) +
  labs(title = "Ahorro agregado y renta disponible en 50 países (1960–1970)",
       subtitle = "Tamaño proporcional al peso de población mayor de 75 años",
       x = "Renta disponible per cápita (USD)", y = "Tasa de ahorro (%)") +
  theme_minimal(base_size = 10.5) +
  theme(panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="57-gasto-personal-eeuu-1940-1960",
        title="Estructura del consumo de los hogares en EE. UU. 1940–1960 (Apiladas 100 %)",
        date="2026-08-24", cats='"Economía", "Historia", "Barras apiladas"', w=7.5, h=4.8,
        fuente=F_DS, nota="Distribución porcentual del gasto personal en cinco grandes partidas entre 1940 y 1960 (`USPersonalExpenditure`).",
        code="""library(dplyr); library(tidyr); library(ggplot2); library(scales)
df <- as.data.frame(USPersonalExpenditure) %>% tibble::rownames_to_column("categoria") %>%
  pivot_longer(-categoria, names_to = "year", values_to = "gasto")
p <- ggplot(df, aes(year, gasto, fill = categoria)) +
  geom_col(position = "fill", width = 0.62, color = "white") +
  scale_y_continuous(labels = percent) +
  scale_fill_brewer(palette = "Set2", name = NULL) +
  labs(title = "Composición del consumo de los hogares en EE. UU. (1940–1960)",
       subtitle = "Proporción de cada partida sobre el gasto total", x = NULL, y = NULL) +
  theme_minimal(base_size = 11) +
  theme(legend.position = "bottom", panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="58-telefonos-mundiales-1951-1961",
        title="Expansión telefónica mundial por región 1951–1961 (Barras agrupadas)",
        date="2026-08-25", cats='"Economía", "Historia", "Barras"', w=7.5, h=5,
        fuente=F_DS, nota="Número de teléfonos (en millones) por región del mundo entre 1951 y 1961 (`WorldPhones`).",
        code="""library(dplyr); library(tidyr); library(ggplot2)
df <- as.data.frame(WorldPhones) %>% tibble::rownames_to_column("year") %>%
  pivot_longer(-year, names_to = "region", values_to = "miles") %>%
  filter(year %in% c("1951","1956","1961"), region %in% c("N.Amer","Europe","Asia","S.Amer")) %>%
  mutate(millones = miles / 1000)
p <- ggplot(df, aes(region, millones, fill = year)) +
  geom_col(position = "dodge", width = 0.7) +
  scale_fill_manual(values = c("1951"="#A9CCE3", "1956"="#2E86C1", "1961"="#1B4F72"), name = "Año") +
  labs(title = "Crecimiento del parque telefónico mundial (1951–1961)",
       subtitle = "Millones de líneas por gran región", x = NULL, y = "Millones de teléfonos") +
  theme_minimal(base_size = 11) +
  theme(legend.position = "top", panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),

    # --- CLIMA, CIENCIA Y MEDIO AMBIENTE (59-68) ---
    dict(
        slug="59-curva-keeling-co2",
        title="Curva de Keeling: CO₂ atmosférico en Mauna Loa 1959–1997 (Serie + tendencia)",
        date="2026-08-26", cats='"Clima y ciencia", "Series temporales", "Líneas"', w=7.5, h=4.8,
        fuente=F_DS, nota="Concentración mensual de CO₂ en partes por millón (ppm) medida en el observatorio de Mauna Loa, Hawái (`co2`).",
        code="""library(ggplot2); library(dplyr)
df <- tibble(t = as.numeric(time(co2)), ppm = as.numeric(co2))
p <- ggplot(df, aes(t, ppm)) +
  geom_line(color = "#2E86C1", linewidth = 0.7) +
  geom_smooth(method = "loess", se = FALSE, color = "#B53838", linewidth = 1) +
  labs(title = "Concentración atmosférica de CO₂ en Mauna Loa (1959–1997)",
       subtitle = "Oscilación estacional mensual y tendencia secular (Curva de Keeling)",
       x = NULL, y = "CO₂ (ppm)") +
  theme_minimal(base_size = 11) +
  theme(panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="60-estacionalidad-co2-polar",
        title="Espiral estacional del CO₂ atmosférico 1959–1997 (Gráfico polar)",
        date="2026-08-27", cats='"Clima y ciencia", "Circular", "Series temporales"', w=6.8, h=6.2,
        fuente=F_DS, nota="Cada vuelta completa representa un año (meses de enero a diciembre); la espiral hacia afuera muestra el aumento acumulado de CO₂.",
        code="""library(ggplot2); library(dplyr)
df <- tibble(year = floor(as.numeric(time(co2))), mes = cycle(co2), ppm = as.numeric(co2))
p <- ggplot(df, aes(factor(mes), ppm, group = year, color = year)) +
  geom_line(linewidth = 0.65, alpha = 0.85) +
  coord_polar() +
  scale_color_viridis_c(option = "C", name = "Año") +
  labs(title = "Espiral climática del CO₂ en Mauna Loa (1959–1997)",
       subtitle = "Concentración mensual (ppm) en coordenadas polares", x = NULL, y = NULL) +
  theme_minimal(base_size = 10.5) +
  theme(plot.title = element_text(face = "bold", hjust = 0.5), plot.subtitle = element_text(hjust = 0.5))"""
    ),
    dict(
        slug="61-anomalias-temperatura-newhaven",
        title="Anomalías de temperatura anual en New Haven 1912–1971 (Barras divergentes)",
        date="2026-08-28", cats='"Clima y ciencia", "Barras divergentes"', w=7.8, h=4.6,
        fuente=F_DS, nota="Desviación de la temperatura media anual respecto al promedio histórico del periodo 1912–1971 (convertida a °C desde `nhtemp`).",
        code="""library(ggplot2); library(dplyr)
df <- tibble(year = as.numeric(time(nhtemp)), c = (as.numeric(nhtemp) - 32) * 5 / 9) %>%
  mutate(anom = c - mean(c))
p <- ggplot(df, aes(year, anom, fill = anom > 0)) +
  geom_hline(yintercept = 0, color = "grey30") +
  geom_col(width = 0.8) +
  scale_fill_manual(values = c("FALSE" = "#2E86C1", "TRUE" = "#C0392B"), labels = c("Más frío", "Más cálido"), name = NULL) +
  labs(title = "Anomalías térmicas anuales en New Haven (1912–1971)",
       subtitle = "Desviación en °C respecto a la media histórica del periodo", x = NULL, y = "Anomalía (°C)") +
  theme_minimal(base_size = 11) +
  theme(legend.position = "top", panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="62-ciclos-solares-manchas",
        title="Ciclos solares de 11 años: manchas solares 1749–1983 (Área temporal)",
        date="2026-08-29", cats='"Clima y ciencia", "Series temporales", "Área apilada"', w=8, h=4.5,
        fuente=F_DS, nota="Media anual de manchas solares mensuales registradas entre 1749 y 1983 (`sunspots`).",
        code="""library(ggplot2); library(dplyr)
df <- tibble(year = floor(as.numeric(time(sunspots))), n = as.numeric(sunspots)) %>%
  group_by(year) %>% summarise(media = mean(n), .groups = "drop")
p <- ggplot(df, aes(year, media)) +
  geom_area(fill = "#D68910", alpha = 0.32) +
  geom_line(color = "#9A5B0B", linewidth = 0.75) +
  labs(title = "Actividad solar histórica: ciclos de 11 años (1749–1983)",
       subtitle = "Número medio anual de manchas solares", x = NULL, y = "Manchas solares") +
  theme_minimal(base_size = 11) +
  theme(panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="63-topografia-volcan-contornos",
        title="Topografía del volcán Maunga Whau (Mapa de curvas de nivel)",
        date="2026-08-30", cats='"Clima y ciencia", "Mapas", "Contornos"', w=7, h=5.5,
        fuente=F_DS, nota="Altitud topográfica en metros sobre una cuadrícula de 10 × 10 metros del volcán Maunga Whau, Auckland (`volcano`).",
        code="""library(ggplot2); library(dplyr)
v <- expand.grid(x = seq_len(nrow(volcano)), y = seq_len(ncol(volcano)))
v$z <- as.vector(volcano)
p <- ggplot(v, aes(x, y, z = z)) +
  geom_contour_filled(bins = 12) +
  geom_contour(color = "white", alpha = 0.35, linewidth = 0.25, bins = 12) +
  coord_equal() +
  scale_fill_viridis_d(option = "E", name = "Altitud (m)") +
  labs(title = "Curvas de nivel del volcán Maunga Whau (Auckland)",
       subtitle = "Elevación topográfica sobre malla de 10 m", x = NULL, y = NULL) +
  theme_void(base_size = 10.5) +
  theme(plot.title = element_text(face = "bold", margin = margin(b = 4)),
        plot.subtitle = element_text(margin = margin(b = 8)))"""
    ),
    dict(
        slug="64-sismos-fiyi-mapa",
        title="Distribución geográfica de 1.000 sismos cerca de Fiyi (Mapa de puntos)",
        date="2026-08-31", cats='"Clima y ciencia", "Mapas", "Dispersión"', w=7.2, h=5.5,
        fuente=F_DS, nota="Localización de 1.000 eventos sísmicos (magnitud > 4.0) cerca de Fiyi desde 1964 (`quakes`), coloreados por profundidad en km.",
        code="""library(ggplot2)
p <- ggplot(quakes, aes(long, lat, color = depth, size = mag)) +
  geom_point(alpha = 0.55) +
  scale_color_viridis_c(option = "B", direction = -1, name = "Prof. (km)") +
  scale_size_continuous(range = c(0.8, 4.2), name = "Magnitud") +
  coord_quickmap() +
  labs(title = "Sismicidad en la fosa de Tonga-Fiyi (1.000 eventos)",
       subtitle = "Color según profundidad del hipocentro y tamaño según magnitud Richter",
       x = "Longitud", y = "Latitud") +
  theme_minimal(base_size = 10.5) +
  theme(panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="65-sismos-profundidad-estaciones",
        title="Magnitud sísmica frente a estaciones detectoras (Densidad 2D + puntos)",
        date="2026-09-01", cats='"Clima y ciencia", "Relaciones", "Contornos"', w=7.5, h=5,
        fuente=F_DS, nota="Relación entre la magnitud Richter de cada sismo y el número de estaciones sismológicas que lo registraron (`quakes`).",
        code="""library(ggplot2)
p <- ggplot(quakes, aes(mag, stations)) +
  geom_point(alpha = 0.25, color = "#2C3E50", size = 1.5) +
  geom_density_2d(color = "#C0392B", linewidth = 0.7) +
  labs(title = "Magnitud del sismo y red de estaciones detectoras",
       subtitle = "Contornos de densidad bidimensional sobre 1.000 eventos",
       x = "Magnitud (Richter)", y = "Estaciones que reportan") +
  theme_minimal(base_size = 11) +
  theme(panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="66-calidad-aire-ozono-temperatura",
        title="Ozono en Nueva York frente a temperatura y viento (Burbujas)",
        date="2026-09-02", cats='"Clima y ciencia", "Relaciones", "Burbujas"', w=7.5, h=5,
        fuente=F_DS, nota="Mediciones diarias en Nueva York entre mayo y septiembre de 1973 (`airquality`). Temperatura convertida a °C.",
        code="""library(ggplot2); library(dplyr)
df <- airquality %>% filter(!is.na(Ozone), !is.na(Solar.R)) %>%
  mutate(temp_c = (Temp - 32) * 5 / 9)
p <- ggplot(df, aes(temp_c, Ozone, color = Wind, size = Solar.R)) +
  geom_point(alpha = 0.78) +
  scale_color_viridis_c(option = "D", direction = -1, name = "Viento (mph)") +
  scale_size_continuous(range = c(1.5, 6), name = "Radiación") +
  labs(title = "Ozono superficial frente a temperatura en Nueva York (1973)",
       subtitle = "Los días más cálidos y con menos viento disparan el ozono",
       x = "Temperatura máxima (°C)", y = "Ozono (ppb)") +
  theme_minimal(base_size = 10.5) +
  theme(panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="67-calendario-ozono-ny",
        title="Calendario diario de ozono en Nueva York mayo–septiembre (Heatmap)",
        date="2026-09-03", cats='"Clima y ciencia", "Heatmap"', w=8, h=4.5,
        fuente=F_DS, nota="Concentración diaria de ozono (ppb) por día del mes y mes en el verano de 1973 (`airquality`).",
        code="""library(ggplot2); library(dplyr)
df <- airquality %>% mutate(mes = factor(Month, levels = 5:9, labels = c("May","Jun","Jul","Ago","Sep")))
p <- ggplot(df, aes(Day, mes, fill = Ozone)) +
  geom_tile(color = "white", linewidth = 0.4) +
  scale_fill_viridis_c(option = "B", direction = -1, na.value = "grey92", name = "Ozono (ppb)") +
  scale_x_continuous(breaks = seq(1, 31, 3)) +
  labs(title = "Calendario de ozono en Nueva York (mayo–septiembre 1973)",
       subtitle = "Gris: días sin medición", x = "Día del mes", y = NULL) +
  theme_minimal(base_size = 11) +
  theme(panel.grid = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="68-caudal-nilo-cambio-regimen",
        title="Caudal anual del río Nilo en Asuán 1871–1970 (Cambio de régimen)",
        date="2026-09-04", cats='"Clima y ciencia", "Historia", "Líneas"', w=7.5, h=4.8,
        fuente=F_DS, nota="Caudal anual del río Nilo (10⁸ m³) en Asuán; medias diferenciadas antes y después de la ruptura hidrológica de 1898 (`Nile`).",
        code="""library(ggplot2); library(dplyr)
df <- tibble(year = as.numeric(time(Nile)), flujo = as.numeric(Nile),
             regimen = ifelse(year <= 1898, "1871–1898", "1899–1970"))
med <- df %>% group_by(regimen) %>% summarise(m = mean(flujo), x1 = min(year), x2 = max(year))
p <- ggplot(df, aes(year, flujo)) +
  geom_line(color = "#2C3E50", linewidth = 0.75) +
  geom_vline(xintercept = 1898.5, linetype = "dashed", color = "#B53838") +
  geom_segment(data = med, aes(x = x1, xend = x2, y = m, yend = m), color = "#B53838", linewidth = 1.1) +
  labs(title = "Caudal anual del río Nilo en Asuán (1871–1970)",
       subtitle = "Líneas rojas: media de cada régimen hidrológico antes y después de 1898",
       x = NULL, y = "Caudal (10⁸ m³)") +
  theme_minimal(base_size = 11) +
  theme(panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),

    # --- ECOLOGÍA Y BIOLOGÍA (69-76) ---
    dict(
        slug="69-pinguinos-elipses-especies",
        title="Morfología de pingüinos antárticos: pico vs. aleta (Elipses de confianza)",
        date="2026-09-05", cats='"Ecología", "Relaciones", "Dispersión"', w=7.5, h=5.2,
        fuente=F_PEN, nota="Longitud del pico frente a longitud de la aleta en 342 pingüinos de tres especies con elipses normales al 95 %.",
        code="""library(palmerpenguins); library(dplyr); library(ggplot2)
df <- penguins %>% filter(!is.na(bill_length_mm), !is.na(flipper_length_mm))
pal <- c("Adelie"="#D97B29", "Chinstrap"="#7D3C98", "Gentoo"="#168075")
p <- ggplot(df, aes(flipper_length_mm, bill_length_mm, color = species, fill = species)) +
  stat_ellipse(geom = "polygon", alpha = 0.14, level = 0.95) +
  geom_point(alpha = 0.78, size = 2.1) +
  scale_color_manual(values = pal, name = "Especie") +
  scale_fill_manual(values = pal, name = "Especie") +
  labs(title = "Separación morfológica de pingüinos en la Antártida",
       subtitle = "Elipses de confianza al 95 % por especie",
       x = "Longitud de aleta (mm)", y = "Longitud de pico (mm)") +
  theme_minimal(base_size = 11) +
  theme(legend.position = "top", panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="70-pinguinos-masa-sexo-boxplot",
        title="Dimorfismo sexual en masa corporal de pingüinos (Boxplot agrupado)",
        date="2026-09-06", cats='"Ecología", "Distribución", "Boxplot"', w=7.5, h=5,
        fuente=F_PEN, nota="Distribución del peso corporal en gramos por especie y sexo en el archipiélago Palmer.",
        code="""library(palmerpenguins); library(dplyr); library(ggplot2)
df <- penguins %>% filter(!is.na(sex), !is.na(body_mass_g)) %>%
  mutate(sexo = recode(as.character(sex), "female" = "Hembra", "male" = "Macho"))
p <- ggplot(df, aes(species, body_mass_g, fill = sexo)) +
  geom_boxplot(alpha = 0.75, width = 0.58, position = position_dodge(0.68), outlier.size = 1.5) +
  scale_fill_manual(values = c("Hembra" = "#E59866", "Macho" = "#2E86C1"), name = NULL) +
  labs(title = "Masa corporal de pingüinos por especie y sexo",
       subtitle = "Gramos · Archipiélago Palmer (Antártida)", x = NULL, y = "Masa corporal (g)") +
  theme_minimal(base_size = 11) +
  theme(legend.position = "top", panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="71-pinguinos-islas-aluvial",
        title="Distribución de especies de pingüinos por isla y sexo (Aluvial)",
        date="2026-09-07", cats='"Ecología", "Flujos", "Aluvial"', w=7.5, h=5,
        fuente=F_PEN, nota="Cruce de isla de muestreo, especie y sexo sobre los 333 ejemplares con registro completo.",
        code="""library(palmerpenguins); library(dplyr); library(ggplot2); library(ggalluvial)
df <- penguins %>% filter(!is.na(sex)) %>% count(island, species, sex)
p <- ggplot(df, aes(axis1 = island, axis2 = species, axis3 = sex, y = n)) +
  geom_alluvium(aes(fill = species), width = 0.22, alpha = 0.75) +
  geom_stratum(width = 0.24, fill = "grey96", color = "grey45") +
  geom_text(stat = "stratum", aes(label = after_stat(stratum)), size = 3.1) +
  scale_x_discrete(limits = c("Isla", "Especie", "Sexo"), expand = c(0.1, 0.05)) +
  scale_fill_manual(values = c("Adelie"="#D97B29", "Chinstrap"="#7D3C98", "Gentoo"="#168075")) +
  labs(title = "Pingüinos muestreados por isla, especie y sexo",
       subtitle = "Diagrama aluvial (n = 333)", y = "Ejemplares", x = NULL) +
  theme_minimal(base_size = 11) +
  theme(legend.position = "none", panel.grid = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="72-iris-densidad-bivariada",
        title="Contornos de densidad 2D en medidas florales de Iris (Contornos)",
        date="2026-09-08", cats='"Ecología", "Contornos", "Distribución"', w=7.5, h=5,
        fuente=F_DS, nota="Densidad bidimensional de longitud y anchura de pétalos en las tres especies del clásico dataset `iris` (Anderson/Fisher).",
        code="""library(ggplot2)
p <- ggplot(iris, aes(Petal.Length, Petal.Width, color = Species)) +
  geom_density_2d(linewidth = 0.75) +
  geom_point(alpha = 0.65, size = 1.8) +
  scale_color_brewer(palette = "Dark2", name = "Especie") +
  labs(title = "Densidad bidimensional de pétalos en tres especies de Iris",
       subtitle = "Curvas de isodensidad sobre 150 ejemplares",
       x = "Longitud del pétalo (cm)", y = "Anchura del pétalo (cm)") +
  theme_minimal(base_size = 11) +
  theme(legend.position = "top", panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="73-ciclo-lince-canadiense",
        title="Ciclos depredador-presa del lince canadiense 1821–1934 (Serie cíclica)",
        date="2026-09-09", cats='"Ecología", "Series temporales", "Líneas"', w=7.8, h=4.6,
        fuente=F_DS, nota="Capturas anuales de lince en el río Mackenzie (Canadá) entre 1821 y 1934 (`lynx`), ejemplo clásico de ciclo ecológico decenal.",
        code="""library(ggplot2); library(dplyr)
df <- tibble(year = as.numeric(time(lynx)), n = as.numeric(lynx))
picos <- df %>% filter(n > 3500)
p <- ggplot(df, aes(year, n)) +
  geom_line(color = "#1E8449", linewidth = 0.85) +
  geom_point(data = picos, color = "#B53838", size = 2.4) +
  labs(title = "Ciclos poblacionales del lince canadiense (1821–1934)",
       subtitle = "Oscilación regular ~10 años · Puntos rojos: máximos > 3.500",
       x = NULL, y = "Capturas anuales") +
  theme_minimal(base_size = 11) +
  theme(panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="74-crecimiento-naranjos",
        title="Curvas de crecimiento individual en naranjos (Líneas longitudinales)",
        date="2026-09-10", cats='"Ecología", "Series temporales", "Líneas"', w=7.5, h=4.8,
        fuente=F_DS, nota="Circunferencia del tronco (mm) medida repetidamente en cinco árboles durante 1.582 días (`Orange`).",
        code="""library(ggplot2)
p <- ggplot(Orange, aes(age, circumference, color = Tree, group = Tree)) +
  geom_line(linewidth = 1) + geom_point(size = 2.4) +
  scale_color_brewer(palette = "Dark2", name = "Árbol") +
  labs(title = "Crecimiento longitudinal del tronco en cinco naranjos",
       subtitle = "Seguimiento repetido desde el día 118 hasta el 1.582",
       x = "Edad (días)", y = "Circunferencia (mm)") +
  theme_minimal(base_size = 11) +
  theme(legend.position = "top", panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="75-cangrejos-morfologia-facetada",
        title="Morfología de cangrejos Leptograpsus por especie y sexo (Facetas)",
        date="2026-09-11", cats='"Ecología", "Relaciones", "Pequeños múltiplos"', w=7.5, h=5,
        fuente="Paquete `MASS` en R (`MASS::crabs`, Campbell & Mahon 1974).",
        nota="Longitud frente a anchura del caparazón (mm) en 200 cangrejos distinguiendo variedad cromática (azul/naranja) y sexo.",
        code="""library(MASS); library(ggplot2); library(dplyr)
df <- crabs %>% mutate(especie = recode(sp, "B" = "Variedad azul", "O" = "Variedad naranja"),
                       sexo = recode(sex, "F" = "Hembra", "M" = "Macho"))
p <- ggplot(df, aes(CL, CW, color = sexo)) +
  geom_point(alpha = 0.72, size = 2) +
  geom_smooth(method = "lm", se = FALSE, linewidth = 0.8) +
  facet_wrap(~especie) +
  scale_color_manual(values = c("Hembra" = "#C0392B", "Macho" = "#1F618D"), name = NULL) +
  labs(title = "Alometría del caparazón en cangrejos Leptograpsus",
       subtitle = "Longitud frente a anchura (mm) por variedad y sexo",
       x = "Longitud del caparazón (mm)", y = "Anchura del caparazón (mm)") +
  theme_minimal(base_size = 11) +
  theme(legend.position = "top", strip.text = element_text(face = "bold"),
        panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="76-iris-violin-sepalos",
        title="Distribución de longitud de sépalos por especie de Iris (Violín)",
        date="2026-09-12", cats='"Ecología", "Distribución", "Violín"', w=7.2, h=4.8,
        fuente=F_DS, nota="Distribución completa de longitud de sépalos (cm) con cuantiles 25 %, 50 % y 75 %.",
        code="""library(ggplot2)
p <- ggplot(iris, aes(Species, Sepal.Length, fill = Species)) +
  geom_violin(alpha = 0.65, draw_quantiles = c(0.25, 0.5, 0.75), color = "grey25") +
  scale_fill_brewer(palette = "Pastel1") +
  labs(title = "Distribución de la longitud del sépalo por especie",
       subtitle = "Líneas horizontales en cuartiles (25 %, mediana y 75 %)",
       x = NULL, y = "Longitud del sépalo (cm)") +
  theme_minimal(base_size = 11) +
  theme(legend.position = "none", panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),

    # --- SOCIEDAD, SALUD, TRANSPORTE Y POLÍTICA COMPARADA (77-88) ---
    dict(
        slug="77-titanic-supervivencia-aluvial",
        title="Supervivencia en el Titanic por clase y sexo (Aluvial)",
        date="2026-09-13", cats='"Sociedad", "Historia", "Aluvial"', w=7.8, h=5.2,
        fuente=F_DS, nota="Desglose de los 2.201 pasajeros y tripulantes del RMS Titanic según clase, sexo y supervivencia (`Titanic`).",
        code="""library(dplyr); library(ggplot2); library(ggalluvial)
df <- as.data.frame(Titanic) %>% filter(Freq > 0) %>%
  mutate(Survived = recode(as.character(Survived), "No" = "Fallecido", "Yes" = "Superviviente"))
p <- ggplot(df, aes(axis1 = Class, axis2 = Sex, axis3 = Survived, y = Freq)) +
  geom_alluvium(aes(fill = Survived), width = 0.22, alpha = 0.75) +
  geom_stratum(width = 0.24, fill = "grey96", color = "grey45") +
  geom_text(stat = "stratum", aes(label = after_stat(stratum)), size = 3) +
  scale_x_discrete(limits = c("Clase", "Sexo", "Resultado"), expand = c(0.1, 0.05)) +
  scale_fill_manual(values = c("Fallecido" = "#B53838", "Superviviente" = "#1E8449")) +
  labs(title = "Supervivencia en el RMS Titanic por clase y sexo",
       subtitle = "Total: 2.201 personas a bordo", y = "Personas", x = NULL) +
  theme_minimal(base_size = 11) +
  theme(legend.position = "none", panel.grid = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="78-paradoja-simpson-berkeley",
        title="Paradoja de Simpson en admisiones de UC Berkeley 1973 (Barras agrupadas)",
        date="2026-09-14", cats='"Sociedad", "Barras"', w=7.5, h=5,
        fuente=F_DS, nota="Tasa de admisión por sexo en los seis mayores departamentos de posgrado de UC Berkeley (`UCBAdmissions`, Bickel et al. 1975).",
        code="""library(dplyr); library(ggplot2)
df <- as.data.frame(UCBAdmissions) %>%
  group_by(Dept, Gender) %>%
  summarise(tasa = 100 * sum(Freq[Admit == "Admitted"]) / sum(Freq), .groups = "drop") %>%
  mutate(Gender = recode(as.character(Gender), "Male" = "Hombres", "Female" = "Mujeres"))
p <- ggplot(df, aes(Dept, tasa, fill = Gender)) +
  geom_col(position = "dodge", width = 0.68) +
  scale_fill_manual(values = c("Hombres" = "#2B5C8F", "Mujeres" = "#D97B29"), name = NULL) +
  labs(title = "Tasa de admisión en UC Berkeley por departamento (1973)",
       subtitle = "Aunque la tasa global favorece a hombres, por departamento no existe sesgo sistemático",
       x = "Departamento", y = "Tasa de admisión (%)") +
  theme_minimal(base_size = 11) +
  theme(legend.position = "top", panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="79-correlacion-cantones-suizos",
        title="Correlación de indicadores socioeconómicos en Suiza 1888 (Matriz)",
        date="2026-09-15", cats='"Sociedad", "Demografía", "Correlación"', w=7, h=5.8,
        fuente=F_DS, nota="Correlación de Pearson entre fertilidad, agricultura, educación, instrucción militar, religión católica y mortalidad infantil en 47 provincias francófonas suizas (`swiss`).",
        code="""library(dplyr); library(ggplot2)
mat <- cor(swiss)
cor_df <- as.data.frame(as.table(mat)) %>% rename(x = Var1, y = Var2, r = Freq)
p <- ggplot(cor_df, aes(x, y, fill = r)) +
  geom_tile(color = "white", linewidth = 0.6) +
  geom_text(aes(label = sprintf("%.2f", r)), size = 3, color = ifelse(abs(cor_df$r) > 0.55, "white", "grey20")) +
  scale_fill_gradient2(low = "#B53838", mid = "#F7F7F7", high = "#1F4E79", midpoint = 0, limits = c(-1, 1), name = "r") +
  coord_equal() +
  labs(title = "Correlación socioeconómica en cantones suizos (1888)",
       subtitle = "47 provincias francófonas (dataset swiss)", x = NULL, y = NULL) +
  theme_minimal(base_size = 10) +
  theme(axis.text.x = element_text(angle = 35, hjust = 1), panel.grid = element_blank(),
        plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="80-fertilidad-educacion-suiza",
        title="Fertilidad frente a educación en provincias suizas de 1888 (Dispersión)",
        date="2026-09-16", cats='"Sociedad", "Demografía", "Dispersión"', w=7.5, h=5,
        fuente=F_DS, nota="Transición demográfica histórica: índice de fertilidad frente a % de población con educación más allá de primaria (`swiss`).",
        code="""library(dplyr); library(ggplot2); library(ggrepel)
df <- swiss %>% tibble::rownames_to_column("provincia")
dest <- df %>% filter(Education > 25 | Fertility < 50 | Fertility > 90)
p <- ggplot(df, aes(Education, Fertility, color = Catholic)) +
  geom_smooth(method = "loess", se = FALSE, color = "grey45", linetype = "dashed") +
  geom_point(size = 2.8, alpha = 0.85) +
  geom_text_repel(data = dest, aes(label = provincia), size = 3, color = "grey20") +
  scale_color_viridis_c(option = "C", name = "% Católico") +
  labs(title = "Transición demográfica en Suiza (1888): educación y fertilidad",
       subtitle = "Color según porcentaje de población católica",
       x = "Educación superior a primaria (%)", y = "Índice de fertilidad") +
  theme_minimal(base_size = 10.5) +
  theme(panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="81-seguridad-vial-cinturon-uk",
        title="Efecto de la ley del cinturón de seguridad en Reino Unido 1969–1984 (Intervención)",
        date="2026-09-17", cats='"Sociedad", "Salud", "Líneas"', w=7.8, h=4.8,
        fuente=F_DS, nota="Conductores fallecidos o heridos graves cada mes en Reino Unido; línea vertical roja marca la obligatoriedad del cinturón el 31 de enero de 1983 (`Seatbelts`).",
        code="""library(ggplot2); library(dplyr)
df <- tibble(t = as.numeric(time(Seatbelts)), victimas = as.numeric(Seatbelts[, "DriversKilled"]),
             ley = as.numeric(Seatbelts[, "law"]))
p <- ggplot(df, aes(t, victimas)) +
  geom_line(color = "#2C3E50", linewidth = 0.75) +
  geom_vline(xintercept = 1983 + 1/12, color = "#C0392B", linetype = "dashed", linewidth = 0.9) +
  annotate("text", x = 1983.2, y = 190, label = "Ley del cinturón (1983)", hjust = 0, color = "#C0392B", size = 3.2, fontface = "bold") +
  labs(title = "Conductores fallecidos al mes en Reino Unido (1969–1984)",
       subtitle = "Serie mensual con línea de intervención legislativa", x = NULL, y = "Fallecidos / mes") +
  theme_minimal(base_size = 11) +
  theme(panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="82-pasajeros-aereos-estacional",
        title="Estacionalidad de pasajeros aéreos internacionales 1949–1960 (Años superpuestos)",
        date="2026-09-18", cats='"Transporte", "Series temporales", "Líneas"', w=7.5, h=5,
        fuente=F_DS, nota="Miles de pasajeros mensuales en aerolíneas internacionales superponiendo cada año para destacar el crecimiento y el pico estival (`AirPassengers`).",
        code="""library(ggplot2); library(dplyr)
df <- tibble(year = floor(as.numeric(time(AirPassengers))),
             mes = factor(cycle(AirPassengers), levels = 1:12, labels = c("Ene","Feb","Mar","Abr","May","Jun","Jul","Ago","Sep","Oct","Nov","Dic")),
             pax = as.numeric(AirPassengers))
p <- ggplot(df, aes(mes, pax, group = year, color = year)) +
  geom_line(linewidth = 0.9) +
  scale_color_viridis_c(option = "D", direction = -1, name = "Año") +
  labs(title = "Crecimiento y estacionalidad del tráfico aéreo (1949–1960)",
       subtitle = "Miles de pasajeros internacionales por mes", x = NULL, y = "Miles de pasajeros") +
  theme_minimal(base_size = 11) +
  theme(panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="83-consumo-vehiculos-clase",
        title="Eficiencia de combustible por clase de vehículo (Boxplot ordenado)",
        date="2026-09-19", cats='"Transporte", "Distribución", "Boxplot"', w=7.5, h=4.8,
        fuente=F_GG, nota="Consumo en autopista (millas por galón) en 234 modelos de automóviles agrupados por segmento (`ggplot2::mpg`).",
        code="""library(ggplot2); library(dplyr); library(forcats)
df <- mpg %>% mutate(class = fct_reorder(class, hwy, .fun = median))
p <- ggplot(df, aes(class, hwy, fill = class)) +
  geom_boxplot(alpha = 0.72, width = 0.6, outlier.alpha = 0.5) +
  coord_flip() +
  scale_fill_brewer(palette = "Set3") +
  labs(title = "Consumo en autopista según tipo de vehículo",
       subtitle = "Millas por galón (mayor valor = menor consumo)", x = NULL, y = "Millas por galón (autopista)") +
  theme_minimal(base_size = 11) +
  theme(legend.position = "none", panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="84-cilindrada-vs-consumo",
        title="Cilindrada frente a consumo en autopista según tracción (Dispersión)",
        date="2026-09-20", cats='"Transporte", "Relaciones", "Dispersión"', w=7.5, h=5,
        fuente=F_GG, nota="Tamaño del motor en litros frente a millas por galón en autopista distinguiendo tracción delantera, trasera y 4×4 (`mpg`).",
        code="""library(ggplot2); library(dplyr)
df <- mpg %>% mutate(traccion = recode(drv, "f"="Delantera", "r"="Trasera", "4"="4x4"))
p <- ggplot(df, aes(displ, hwy, color = traccion)) +
  geom_point(alpha = 0.75, size = 2.2) +
  geom_smooth(method = "loess", se = FALSE, linewidth = 0.9) +
  scale_color_manual(values = c("Delantera"="#1F618D", "Trasera"="#C0392B", "4x4"="#1E8449"), name = "Tracción") +
  labs(title = "Cilindrada del motor frente a eficiencia en autopista",
       subtitle = "Curvas suavizadas por tipo de tracción", x = "Cilindrada (litros)", y = "Millas por galón") +
  theme_minimal(base_size = 11) +
  theme(legend.position = "top", panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="85-mapa-criminalidad-eeuu",
        title="Tasa de agresiones por estado en EE. UU. en 1973 (Mapa estatal)",
        date="2026-09-21", cats='"Sociedad", "Mapas", "Coropletas"', w=7.8, h=5,
        fuente=F_DS, nota="Detenciones por agresión por cada 100.000 habitantes en los 48 estados continentales (`USArrests`, 1973).",
        code="""library(dplyr); library(ggplot2); library(maps)
df <- USArrests %>% tibble::rownames_to_column("region") %>% mutate(region = tolower(region))
usa <- map_data("state") %>% left_join(df, by = "region")
p <- ggplot(usa, aes(long, lat, group = group, fill = Assault)) +
  geom_polygon(color = "white", linewidth = 0.25) +
  coord_quickmap() +
  scale_fill_viridis_c(option = "A", direction = -1, name = "Por 100k hab.") +
  labs(title = "Tasa de detenciones por agresión en Estados Unidos (1973)",
       subtitle = "Por cada 100.000 habitantes (estados continentales)") +
  theme_void(base_size = 10.5) +
  theme(legend.position = "bottom", legend.key.width = unit(1.5, "cm"),
        plot.title = element_text(face = "bold", margin = margin(b = 4)),
        plot.subtitle = element_text(margin = margin(b = 8)))"""
    ),
    dict(
        slug="86-pobreza-universidad-midwest",
        title="Pobreza frente a titulación universitaria en 437 condados (Dispersión)",
        date="2026-09-22", cats='"Sociedad", "Economía", "Dispersión"', w=7.5, h=5.2,
        fuente=F_GG, nota="Condados de cinco estados del Medio Oeste estadounidense (`ggplot2::midwest`, Censo 2000).",
        code="""library(ggplot2)
p <- ggplot(midwest, aes(percollege, percbelowpoverty, color = state)) +
  geom_point(alpha = 0.65, size = 2) +
  geom_smooth(method = "lm", se = FALSE, linewidth = 0.8) +
  scale_color_brewer(palette = "Set1", name = "Estado") +
  labs(title = "Educación universitaria y tasa de pobreza en el Medio Oeste",
       subtitle = "437 condados en IL, IN, MI, OH y WI",
       x = "Población con estudios universitarios (%)", y = "Población bajo el umbral de pobreza (%)") +
  theme_minimal(base_size = 10.5) +
  theme(legend.position = "top", panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="87-kaplan-meier-supervivencia",
        title="Curva de supervivencia de Kaplan-Meier por sexo (Escalonado clínico)",
        date="2026-09-23", cats='"Salud", "Escalonado"', w=7.5, h=5,
        fuente="North Central Cancer Treatment Group (paquete `survival::lung` en R).",
        nota="Estimador de Kaplan-Meier de probabilidad de supervivencia a lo largo del tiempo en días (n = 228 pacientes con cáncer de pulmón avanzado).",
        code="""library(survival); library(dplyr); library(ggplot2); library(scales)
fit <- survfit(Surv(time, status == 2) ~ sex, data = lung)
km <- tibble(time = fit$time, surv = fit$surv, lower = fit$lower, upper = fit$upper,
             sexo = rep(c("Hombres", "Mujeres"), fit$strata))
p <- ggplot(km, aes(time, surv, color = sexo, fill = sexo)) +
  geom_ribbon(aes(ymin = lower, ymax = upper), alpha = 0.16, color = NA) +
  geom_step(linewidth = 1) +
  scale_y_continuous(labels = percent, limits = c(0, 1)) +
  scale_color_manual(values = c("Hombres" = "#1F618D", "Mujeres" = "#C0392B"), name = NULL) +
  scale_fill_manual(values = c("Hombres" = "#1F618D", "Mujeres" = "#C0392B"), name = NULL) +
  labs(title = "Curvas de supervivencia de Kaplan-Meier por sexo",
       subtitle = "Estudio clínico NCCTG (bandas de confianza al 95 %)",
       x = "Tiempo de seguimiento (días)", y = "Probabilidad de supervivencia") +
  theme_minimal(base_size = 11) +
  theme(legend.position = "top", panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"))"""
    ),
    dict(
        slug="88-voto-republicano-eeuu-historico",
        title="Un siglo de voto republicano por estado en EE. UU. 1856–1976 (Heatmap)",
        date="2026-09-24", cats='"Elecciones", "Historia", "Heatmap"', w=8, h=7.5,
        fuente="Paquete `cluster` en R (`cluster::votes.repub`).",
        nota="Porcentaje de voto al candidato presidencial republicano en elecciones presidenciales estadounidenses desde 1856 hasta 1976.",
        code="""library(cluster); library(dplyr); library(tidyr); library(ggplot2); library(forcats)
df <- as.data.frame(votes.repub) %>% tibble::rownames_to_column("estado") %>%
  pivot_longer(-estado, names_to = "year", values_to = "pct") %>%
  mutate(year = as.integer(sub("^X", "", year))) %>%
  filter(year >= 1900)
ord <- df %>% group_by(estado) %>% summarise(m = mean(pct, na.rm = TRUE)) %>% arrange(m) %>% pull(estado)
df <- df %>% mutate(estado = factor(estado, levels = ord))
p <- ggplot(df, aes(factor(year), estado, fill = pct)) +
  geom_tile(color = "white", linewidth = 0.2) +
  scale_fill_gradient2(low = "#1F618D", mid = "#F7F7F7", high = "#B53838", midpoint = 50, na.value = "grey90", name = "% Rep.") +
  labs(title = "Voto presidencial republicano por estado (1900–1976)",
       subtitle = "Azul < 50 % · Rojo > 50 % · Realineamiento del Sur tras 1964", x = NULL, y = NULL) +
  theme_minimal(base_size = 8.5) +
  theme(axis.text.x = element_text(angle = 45, hjust = 1), panel.grid = element_blank(),
        plot.title = element_text(face = "bold", size = 12))"""
    ),
]

assert len(CHARTS) == 50, f"Expected 50, got {len(CHARTS)}"
for c in CHARTS:
    d = ENTRIES / c["slug"]
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.qmd").write_text(HEADER.format(**c), encoding="utf-8")

print(f"Generadas {len(CHARTS)} nuevas entradas (39 a 88) en {ENTRIES}")
