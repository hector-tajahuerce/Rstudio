# Extrae tablas limpias en CSV desde el Excel oficial de SIPRI
suppressPackageStartupMessages({
  library(readxl)
  library(dplyr)
  library(tidyr)
  library(readr)
})

xlsx <- "entries/01-nato-defense-spending/data/SIPRI-Milex-data-1949-2025_v1.2.xlsx"

leer_hoja <- function(sheet, skip, val_name) {
  df <- read_excel(xlsx, sheet = sheet, skip = skip)
  yr_cols <- grep("^[0-9]{4}$", names(df), value = TRUE)
  df %>%
    rename(Country = 1) %>%
    filter(!is.na(Country), !grepl("^Regional|^Africa|^Americas|^Asia|^Europe|^Middle East|^World|^Notes", Country)) %>%
    select(Country, all_of(yr_cols)) %>%
    mutate(across(all_of(yr_cols), ~ suppressWarnings(as.numeric(.x)))) %>%
    pivot_longer(all_of(yr_cols), names_to = "year", values_to = val_name) %>%
    mutate(year = as.integer(year)) %>%
    filter(!is.na(.data[[val_name]]))
}

gdp  <- leer_hoja("Share of GDP", 5, "gdp_share") %>% mutate(gdp_share = gdp_share * 100)
cst  <- leer_hoja("Constant (2024) US$", 5, "const_usd_m")
pc   <- leer_hoja("Per capita", 6, "per_capita")
govt <- leer_hoja("Share of Govt. spending", 7, "govt_share") %>% mutate(govt_share = govt_share * 100)

milex <- full_join(gdp, cst, by = c("Country", "year")) %>%
  full_join(pc, by = c("Country", "year")) %>%
  full_join(govt, by = c("Country", "year"))

write_csv(milex, "data/sipri_milex.csv")

# Regional totals
reg_raw <- read_excel(xlsx, sheet = "Regional totals", skip = 13)
yr_reg <- grep("^[0-9]{4}$", names(reg_raw), value = TRUE)
reg <- reg_raw %>%
  rename(Region = 1) %>%
  filter(Region %in% c("Africa", "Americas", "Asia & Oceania", "Europe", "Middle East")) %>%
  select(Region, all_of(yr_reg)) %>%
  mutate(across(all_of(yr_reg), ~ suppressWarnings(as.numeric(.x)))) %>%
  pivot_longer(all_of(yr_reg), names_to = "year", values_to = "usd_bn") %>%
  mutate(year = as.integer(year)) %>%
  filter(!is.na(usd_bn))

write_csv(reg, "data/sipri_regional.csv")
cat("OK SIPRI:", nrow(milex), "filas milex,", nrow(reg), "filas regional\n")
