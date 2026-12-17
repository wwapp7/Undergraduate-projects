set.seed(2022)

daty <- seq(as.Date("2022-01-03"), as.Date("2022-12-30"), by = "day")
daty <- daty[!format(daty, "%u") %in% c("6", "7")]
n <- length(daty)

spolki <- data.frame(
  ticker = c("alf", "bet", "gam", "del", "eps", "zet", "eta", "the"),
  sektor = c(1, 2, 3, 1, 3, 2, 1, 2),
  beta_rynku = c(1.1, 0.8, 0.9, 1.3, 1.0, 0.7, 1.2, 0.9),
  ladunek_sektora = c(0.9, 0.8, 1.0, 1.0, 0.9, 0.6, 0.7, 0.8),
  zmiennosc_wlasna = c(0.011, 0.010, 0.012, 0.013, 0.011, 0.012, 0.014, 0.010),
  dryf = c(-0.0010, 0.0004, -0.0002, -0.0014, 0.0001, 0.0006, -0.0008, 0.0003),
  cena_poczatkowa = c(184.20, 96.50, 412.80, 57.35, 1248.00, 73.90, 321.40, 148.75)
)

rynek <- rnorm(n, 0, 0.009)
sektory <- matrix(rnorm(n * 3, 0, 0.011), n, 3)

ceny <- sapply(seq_len(nrow(spolki)), function(i) {
  s <- spolki[i, ]
  stopy <- s$dryf + s$beta_rynku * rynek + s$ladunek_sektora * sektory[, s$sektor] +
    rnorm(n, 0, s$zmiennosc_wlasna)
  stopy[1] <- 0
  round(s$cena_poczatkowa * exp(cumsum(stopy)), 2)
})
colnames(ceny) <- spolki$ticker

katalog <- if (basename(getwd()) == "demo") "." else file.path("data", "demo")
write.csv(data.frame(Data = daty, ceny), file.path(katalog, "ceny_demo.csv"), row.names = FALSE)
