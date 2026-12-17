library(shiny)
library(bslib)
library(readr)
library(dplyr)
library(tidyr)
library(ggplot2)
library(NbClust)
library(cluster)
library(DT)

spolki_stooq <- c("TransDigm Group" = "tdg",
            "Broadcom" = "avgo",
            "Mettler-Toledo International" = "mtd",
            "Fair Isaac" = "fico",
            "Chipotle Mexican Grill" = "cmg",
            "AutoZone" = "azo",
            "Booking Holdings" = "bkng",
            "NVR" = "nvr")
tryb_demo <- !all(file.exists(file.path("data", paste0(spolki_stooq, "_us_d.csv"))))

spolki <- if (tryb_demo) {
  c("Spółka Alfa" = "alf",
    "Spółka Beta" = "bet",
    "Spółka Gamma" = "gam",
    "Spółka Delta" = "del",
    "Spółka Epsilon" = "eps",
    "Spółka Zeta" = "zet",
    "Spółka Eta" = "eta",
    "Spółka Theta" = "the")
} else {
  spolki_stooq
}
nazwy_spolek <- setNames(names(spolki), spolki)

metody <- c("Complete" = "complete",
            "Ward D" = "ward.D",
            "Ward D2" = "ward.D2",
            "Single" = "single",
            "Average" = "average",
            "McQuitty" = "mcquitty",
            "Median" = "median",
            "Centroid" = "centroid")

metody_na_kwadratach <- c("ward.D", "centroid", "median")

indeksy_nbclust <- c("kl", "ch", "hartigan", "cindex", "db", "silhouette", "duda",
                     "pseudot2", "ratkowsky", "ball", "ptbiserial", "mcclain",
                     "gamma", "gplus", "tau", "dunn", "sdindex", "sdbw")

wczytaj_spolke <- function(ticker) {
  read_csv(file.path("data", paste0(ticker, "_us_d.csv")),
           col_types = cols(Data = col_date(), .default = col_double())) |>
    dplyr::select(Data, Zamkniecie) |>
    dplyr::rename(!!ticker := Zamkniecie)
}

ceny <- if (tryb_demo) {
  read_csv(file.path("data", "demo", "ceny_demo.csv"),
           col_types = cols(Data = col_date(), .default = col_double()))
} else {
  Reduce(function(a, b) dplyr::inner_join(a, b, by = "Data"), lapply(spolki, wczytaj_spolke))
}
ceny <- dplyr::arrange(ceny, Data)

kolor_tla <- "#1A1D23"
kolor_tekstu <- "#E4E6EB"
kolor_pomocniczy <- "#8A919E"
kolor_siatki <- "#2C313A"
kolor_akcentu <- "#4FA3E0"
paleta <- c("#4FA3E0", "#F28E2B", "#59A14F", "#E15759", "#B07AA1", "#EDC948", "#76B7B2", "#FF9DA7")

motyw <- bs_theme(
  version = 5,
  bg = "#121418",
  fg = kolor_tekstu,
  primary = kolor_akcentu,
  secondary = "#2C313A",
  base_font = font_google("Inter", local = FALSE),
  "card-bg" = kolor_tla,
  "card-border-color" = "#262A31"
)

motyw_wykresu <- theme_minimal(base_size = 13) +
  theme(plot.background = element_rect(fill = kolor_tla, colour = NA),
        panel.background = element_rect(fill = kolor_tla, colour = NA),
        panel.grid.major = element_line(colour = kolor_siatki),
        panel.grid.minor = element_blank(),
        text = element_text(colour = kolor_tekstu),
        axis.text = element_text(colour = kolor_pomocniczy),
        axis.title = element_text(colour = kolor_pomocniczy),
        legend.position = "bottom",
        legend.title = element_blank())

wspolrzedne_dendrogramu <- function(drzewo, grupy) {
  n <- length(drzewo$order)
  pozycja <- match(seq_len(n), drzewo$order)
  x <- numeric(n - 1)
  liscie <- vector("list", n - 1)
  segmenty <- list()
  for (i in seq_len(n - 1)) {
    dzieci <- drzewo$merge[i, ]
    info <- lapply(dzieci, function(d) {
      if (d < 0) list(x = pozycja[-d], h = 0, liscie = -d)
      else list(x = x[d], h = drzewo$height[d], liscie = liscie[[d]])
    })
    x[i] <- mean(c(info[[1]]$x, info[[2]]$x))
    liscie[[i]] <- c(info[[1]]$liscie, info[[2]]$liscie)
    h <- drzewo$height[i]
    for (dz in info) {
      g <- unique(grupy[dz$liscie])
      segmenty[[length(segmenty) + 1]] <- data.frame(
        x = dz$x, xend = dz$x, y = dz$h, yend = h,
        grupa = if (length(g) == 1) as.character(g) else NA)
    }
    g <- unique(grupy[liscie[[i]]])
    segmenty[[length(segmenty) + 1]] <- data.frame(
      x = info[[1]]$x, xend = info[[2]]$x, y = h, yend = h,
      grupa = if (length(g) == 1) as.character(g) else NA)
  }
  dplyr::bind_rows(segmenty)
}

ui <- page_sidebar(
  title = div(class = "d-flex align-items-baseline gap-3 px-4 py-3 naglowek",
              span("Klasteryzacja szeregów czasowych", class = "fs-5 fw-semibold"),
              span(if (tryb_demo) "dane demonstracyjne (syntetyczne)" else "notowania 2022",
                   class = "text-secondary small")),
  window_title = "Klasteryzacja szeregów czasowych",
  fillable = FALSE,
  theme = motyw,
  tags$head(tags$style(HTML("
    .naglowek { border-bottom: 1px solid #262A31; background-color: #16191E; }
    table.dataTable { font-size: 0.92rem; }
    table.dataTable th { white-space: nowrap; }
    .card table.dataTable { --bs-table-bg: transparent; background: transparent; }
    .card-header { font-weight: 600; border-bottom-color: #262A31; }
    .value-box-title { color: #8A919E; }
    .bslib-value-box .value-box-value { font-weight: 700; }
    .text-secondary { color: #8A919E !important; }
    table.dataTable tbody td { vertical-align: middle; }
    .form-check-input:checked { background-color: #4FA3E0; border-color: #4FA3E0; }
  "))),
  sidebar = sidebar(
    width = 300,
    checkboxGroupInput("spolki", "Spółki (min. 4)", choices = spolki, selected = spolki),
    selectInput("metoda", "Metoda łączenia skupień", choices = metody, selected = "complete"),
    sliderInput("liczbaKlastrow", "Liczba klastrów", min = 2, max = length(spolki) - 1,
                value = 3, step = 1, ticks = FALSE),
    hr(),
    p(class = "text-secondary small",
      "Odległość między spółkami: √((1 − r) / 2), gdzie r to korelacja dziennych",
      "logarytmicznych stóp zwrotu. Metody Ward D, Median i Centroid otrzymują jej kwadrat.")
  ),
  layout_column_wrap(
    width = 1 / 3, fill = FALSE,
    value_box(title = "Proponowana liczba klastrów",
              value = uiOutput("optymalnaLiczba"),
              p("najczęstszy wynik indeksów NbClust", class = "text-secondary small")),
    value_box(title = "Jakość podziału",
              value = uiOutput("jakoscPodzialu"),
              p("wskaźnik sylwetkowy, od −1 do 1", class = "text-secondary small")),
    value_box(title = "Średnia korelacja stóp zwrotu",
              value = uiOutput("sredniaKorelacja"),
              p("między wybranymi spółkami", class = "text-secondary small"))
  ),
  layout_columns(
    col_widths = c(7, 5),
    card(full_screen = TRUE, card_header("Dendrogram"),
         plotOutput("drzewko", height = "340px")),
    card(full_screen = TRUE, card_header("Głosy indeksów NbClust"),
         plotOutput("OptymalnaLiczbaKlastrow", height = "340px"))
  ),
  layout_columns(
    col_widths = c(6, 6),
    card(card_header("Przydział spółek do grup"), DTOutput("grupy")),
    card(full_screen = TRUE,
         card_header(class = "d-flex justify-content-between align-items-center",
                     "Kurs spółek z grupy",
                     div(style = "width: 150px; margin-bottom: -1rem;",
                         selectInput("numerGrupy", NULL, choices = NULL))),
         plotOutput("wykresGrupy", height = "340px"))
  )
)

server <- function(input, output, session) {

  wystarczajaco_spolek <- reactive(length(input$spolki) >= 4)

  wybrane <- reactive({
    validate(need(length(input$spolki) >= 4, "Wybierz co najmniej 4 spółki."))
    spolki[spolki %in% input$spolki]
  })

  stopy_zwrotu <- reactive({
    s <- diff(log(as.matrix(ceny[, wybrane()])))
    colnames(s) <- wybrane()
    s
  })

  odleglosc_spolek <- reactive({
    d <- (1 - cor(stopy_zwrotu())) / 2
    d[d < 0] <- 0
    as.dist(sqrt(d))
  })

  macierz_odleglosci <- reactive({
    d <- odleglosc_spolek()
    if (input$metoda %in% metody_na_kwadratach) d^2 else d
  })

  drzewo <- reactive(hclust(macierz_odleglosci(), method = input$metoda))

  liczba_klastrow <- reactive({
    req(input$liczbaKlastrow)
    min(input$liczbaKlastrow, length(wybrane()) - 1)
  })

  grupy <- reactive(cutree(drzewo(), k = liczba_klastrow()))

  wyniki_nbclust <- reactive({
    n <- length(wybrane())
    dane <- t(scale(stopy_zwrotu()))
    poprzednie_urzadzenie <- dev.cur()
    pdf(NULL)
    nowe_urzadzenie <- dev.cur()
    on.exit({
      dev.off(nowe_urzadzenie)
      if (poprzednie_urzadzenie > 1) dev.set(poprzednie_urzadzenie)
    }, add = TRUE)
    wyniki <- sapply(indeksy_nbclust, function(indeks) {
      tryCatch({
        invisible(capture.output(
          wynik <- suppressWarnings(NbClust(dane, diss = macierz_odleglosci(), distance = NULL,
                                            min.nc = 2, max.nc = n - 1,
                                            method = input$metoda, index = indeks))
        ))
        wynik$Best.nc[["Number_clusters"]]
      }, error = function(e) NA)
    })
    wyniki <- wyniki[is.finite(wyniki) & wyniki >= 2 & wyniki <= n - 1]
    data.frame(liczba = 2:(n - 1)) |>
      dplyr::mutate(glosy = sapply(liczba, function(k) sum(wyniki == k)))
  })

  optymalna_liczba <- reactive({
    w <- wyniki_nbclust()
    if (sum(w$glosy) == 0) return(NA_integer_)
    w$liczba[which.max(w$glosy)]
  })

  observeEvent(input$spolki, {
    n <- length(input$spolki)
    if (n >= 4) {
      updateSliderInput(session, "liczbaKlastrow", max = n - 1,
                        value = min(input$liczbaKlastrow, n - 1))
    }
  }, ignoreNULL = FALSE)

  observeEvent(grupy(), {
    k <- max(grupy())
    wybrana <- if (isTRUE(as.integer(input$numerGrupy) <= k)) input$numerGrupy else 1
    updateSelectInput(session, "numerGrupy",
                      choices = setNames(seq_len(k), paste("Grupa", seq_len(k))),
                      selected = wybrana)
  })

  output$optymalnaLiczba <- renderUI({
    if (!wystarczajaco_spolek()) return("–")
    k <- optymalna_liczba()
    if (is.na(k)) span("brak rekomendacji", class = "fs-5") else k
  })

  output$jakoscPodzialu <- renderUI({
    if (!wystarczajaco_spolek()) return("–")
    s <- mean(silhouette(grupy(), odleglosc_spolek())[, "sil_width"])
    formatC(s, format = "f", digits = 2, decimal.mark = ",")
  })

  output$sredniaKorelacja <- renderUI({
    if (!wystarczajaco_spolek()) return("–")
    r <- cor(stopy_zwrotu())
    formatC(mean(r[upper.tri(r)]), format = "f", digits = 2, decimal.mark = ",")
  })

  output$OptymalnaLiczbaKlastrow <- renderPlot({
    w <- wyniki_nbclust()
    validate(need(sum(w$glosy) > 0, "Żaden indeks NbClust nie wskazał liczby klastrów – brak rekomendacji."))
    w <- w |> dplyr::mutate(optymalna = liczba == optymalna_liczba())
    ggplot(w, aes(factor(liczba), glosy, fill = optymalna)) +
      geom_col(width = 0.65) +
      geom_text(aes(label = glosy), vjust = -0.5, colour = kolor_tekstu, size = 4.5) +
      scale_fill_manual(values = c(`TRUE` = kolor_akcentu, `FALSE` = "#3A404A"), guide = "none") +
      scale_y_continuous(breaks = function(l) seq(0, ceiling(l[2]), by = max(1, ceiling(l[2] / 5))),
                         expand = expansion(mult = c(0, 0.15))) +
      labs(x = "Liczba klastrów", y = "Liczba indeksów") +
      motyw_wykresu +
      theme(panel.grid.major.x = element_blank())
  })

  output$drzewko <- renderPlot({
    d <- drzewo()
    g <- grupy()
    segmenty <- wspolrzedne_dendrogramu(d, g)
    etykiety <- data.frame(y = seq_along(d$order),
                           nazwa = nazwy_spolek[d$labels[d$order]],
                           grupa = as.character(g[d$order]))
    zakres <- max(d$height)
    ggplot() +
      geom_segment(data = segmenty, aes(x = y, xend = yend, y = x, yend = xend, colour = grupa),
                   linewidth = 1.1, lineend = "round") +
      geom_text(data = etykiety, aes(x = -zakres * 0.03, y = y, label = nazwa, colour = grupa),
                hjust = 1, size = 5) +
      scale_colour_manual(values = setNames(paleta, seq_along(paleta)), na.value = kolor_pomocniczy,
                          guide = "none") +
      scale_x_continuous(limits = c(-zakres * 0.75, zakres * 1.05), expand = c(0, 0),
                         breaks = function(l) scales::breaks_pretty()(c(0, l[2]))) +
      labs(x = "Wysokość połączenia", y = NULL) +
      motyw_wykresu +
      theme(axis.text.y = element_blank(), panel.grid.major.y = element_blank())
  })

  output$grupy <- renderDT({
    s <- stopy_zwrotu()
    tabela <- data.frame(
      Grupa = grupy(),
      Spolka = nazwy_spolek[colnames(s)],
      Ticker = toupper(colnames(s)),
      Zmiana = exp(colSums(s)) - 1,
      Zmiennosc = apply(s, 2, sd) * sqrt(252)
    ) |>
      dplyr::arrange(Grupa, Spolka)
    datatable(tabela, rownames = FALSE, style = "auto", class = "compact",
              colnames = c("Grupa", "Spółka", "Ticker", "Zwrot 2022", "Zmienność"),
              options = list(dom = "t", paging = FALSE, ordering = FALSE,
                             columnDefs = list(list(className = "dt-center", targets = c(0, 2))))) |>
      formatPercentage(c("Zmiana", "Zmiennosc"), digits = 1, dec.mark = ",") |>
      formatStyle("Grupa", color = styleEqual(seq_along(paleta), paleta), fontWeight = "bold") |>
      formatStyle("Zmiana", color = styleInterval(0, c("#E15759", "#59A14F")))
  })

  output$wykresGrupy <- renderPlot({
    req(input$numerGrupy)
    g <- grupy()
    wybrane_spolki <- names(g)[g == as.integer(input$numerGrupy)]
    dane <- ceny |>
      dplyr::select(Data, all_of(unname(wybrane()))) |>
      dplyr::mutate(dplyr::across(-Data, ~ 100 * .x / dplyr::first(.x))) |>
      pivot_longer(-Data, names_to = "ticker", values_to = "kurs") |>
      dplyr::mutate(nazwa = nazwy_spolek[ticker],
             w_grupie = ticker %in% wybrane_spolki)
    kolory <- setNames(paleta[seq_along(wybrane_spolki)], nazwy_spolek[wybrane_spolki])
    ggplot(dane, aes(Data, kurs, group = nazwa)) +
      geom_hline(yintercept = 100, colour = kolor_pomocniczy, linetype = "dashed") +
      geom_line(data = dplyr::filter(dane, !w_grupie), colour = "#3A404A", linewidth = 0.6) +
      geom_line(data = dplyr::filter(dane, w_grupie), aes(colour = nazwa), linewidth = 1.1) +
      scale_colour_manual(values = kolory) +
      guides(colour = guide_legend(nrow = 2)) +
      scale_x_date(date_labels = "%m.%Y", date_breaks = "2 months") +
      labs(x = NULL, y = "Kurs (3.01.2022 = 100)") +
      motyw_wykresu
  })
}

shinyApp(ui = ui, server = server)
