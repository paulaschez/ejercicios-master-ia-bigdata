# Actividad 2.4 Paula Sánchez Vélez
# Antes que nada cargamos las librerias necesarias (para la ampliación)
library(ggplot2)


# Parte 1: Z-Test
# ===============
# Experimento: ¿Cambiar la pasta térmica de procesadores cambia o no la temperatura media de los mismos?
print("EXPERIMENTO 1: CAMBIO DE PASTA TÉRMICA")
# 1. Simulacion de Datos

# Generamos una muestra de 50 con una media de 58 y desviacion tipica de 5
set.seed(123)
muestra_cpus <- rnorm(n = 50, mean = 58, sd = 5)


# 2. Planteamiento de Hipótesis (Bilateral):
# H0 (hipótesis nula) -> La media sigue siendo 60ºC
# H1 (hipótesis alternativa) -> La media es distinta de 60ºC


# 3. Cálculo de Z-Score

# Calculamos Z-Score manualmente mediante la formula
media_muestral <- mean(muestra_cpus)
mu_teorica <- 60
sigma_conocida <- 5
n <- 50

z_score <- (media_muestral - mu_teorica) / (sigma_conocida / sqrt(n))
cat("Z-score:",z_score)

# Calculamos el p-valor. Como la hipótesis es bilateral, lo multiplicamos por 2
p_valor <- 2 * pnorm(-abs(z_score))
cat("P-Valor:", p_valor)

# Interpretación 
cat("\nConclusión experimento 1:\n")
cat("Tras analizar las pruebas en realizadas en 50 unidades, confirmamos con un 95% de confianza",
    "que el cambio de pasta térmica tiene un impacto real en la temperatura de los procesadores.",
    "Hemos logrado reducir la temperatura media por debajo de los 60ºC habituales, lo que nos permite asegurar",
    "al mercado un producto más eficiente, con menor riesgo de sobrecalientamiento y con mayor vida útil.\n\n")


# Parte 2: T-Test
# ===============
# Experimento: ¿La nueva funcionalidad de "Pedido Rápido" reduce el tiempo de entrega?
print("EXPERIMENTO 2 parte 1: PEDIDO RÁPIDO")


# 1. Simulación de los datos
tiempos_nuevos <- c(28, 29, 30, 25, 27, 29, 31, 24, 26, 29,
                    28, 27, 30, 26, 25, 28, 29, 30, 24, 27)

# 2. Planteamiento de Hipótesis (unilateral)
# H0 (hipótesis nula) -> El tiempo es mayor o igual a 30 min (el tiempo actual de entrega)
# H1 (hipótesis alternativa) -> El tiempo es menor a 30 min


# AMPLIACIÓN (1): Test de Shapiro-Wilk
# ------------------------------------
# Verifica si los datos siguen una distribución normal:
# H0: La variable presenta una distribución normal
# H1: La variable presenta una distribución no normal

# Es apicable a muestras compuestas por menos de 50 elementos (es aplicable a la nuestra)

shapiro.test(tiempos_nuevos)
# Como el p valor (0.3337) es mayor a alfa, no se rechaza la hipótesis nula.
# Si la distribución de los datos no fuera normal, la prueba t no sería válida, ya que es una muestra pequeña
# En ese caso, usaríamos Wilcoxon que es la alternativa no paramétrica al T-test 

# Para una muestra (Pedido rápido):
resultado_wilcox1 <- wilcox.test(tiempos_nuevos, mu = 30, alternative = "less")

# Para dos muestras (Android vs iOS):
resultado_wilcox2 <- wilcox.test(gasto_android, gasto_ios)

# Se utiliza cuando los datos no siguen una distribución normal o 
# cuando el tamaño de la muestra es muy pequeño y presenta valores extremos.


# Ejecución del T-test
resultado_t <- t.test(tiempos_nuevos, mu=30, alternative = "less")
print(resultado_t)
cat("\nConclusión experimento 2 (parte 1):\n")
cat("La nueva funcionalidad es un éxito rotundo. Con certeza estadística casi absoluta (superior al 99.9%),",
    "podemos afirmar que el 'Pedido Rápido' baja los tiempos de entrega del límite de 30 min. El promedio",
    "actual es de 27.6 min, que podemos utilizar para atraer clientes que valoran la rapidez.\n\n")

print("EXPERIMENTO 2 parte 2: GASTO ANDROID VS APPLE")
# Comparación de dos muestras
gasto_android <- rnorm(30, mean=15, sd=5)
gasto_ios <- rnorm(30, mean=18, sd=5) # Simulamos que gastan más

# Test Bilateral (two.sided)
resultado_t2 <- t.test(gasto_android, gasto_ios, alternative = "two.sided", var.equal = FALSE)
print(resultado_t2)
cat("\nConclusión experimento 2 (parte 2):\n")
cat("Hemos detectado una diferencia significativa en el comportamiento de gasto entre los usuarios de cada",
    "sistema operativo. Los clientes iOS tienen un ticket mayor (aprox 4 euros más). Recomendamos campañas",
    "de marketing dirigidas específicamente a usuarios Apple para maximizar el retorno de la inversión.\n\n")

# AMPLIACION 2: Gráfico de densidad
# ---------------------------------
Gasto <- c(gasto_android, gasto_ios)
Sistema <- rep(c("Android", "iOS"), each = 30)
cols <- c("#F76D5E", "#72D8FF")

df <- data.frame(Gasto, Sistema )
grafico <- ggplot(df, aes(x = Gasto, colour = Sistema, fill = Sistema)) +
  geom_density(alpha = 0.7) + 
  scale_fill_manual(values = cols)  +
  ggtitle("Densidad de Gasto: Android vs iOS") +
  theme_minimal()
print(grafico)

# El gráfico de densidad confirma el diagnóstico del T-test. Aunque existe un área
# de solapamiento entre ambos grupos, se observa que la distribución de iOS (azul)
# tiene su punto máximo desplazado hacia la derecha en comparación con Android (rojo).
# La probabilidad de encontrar usuarios con tickets de compra altos es mayor en la 
# plataforma iOS, validando la diferencia de medias encontrada en el test estadístico.

# Parte 3: Chi-Cuadrado
# =====================
# Experimento: ¿La tasa de clicks depende del tipo de campaña (A / B)?
print("EXPERIMENTO 3: CAMPAÑAS DE EMAIL DE MARKETING")

# 1. Creacion de la tabla de contingencia
# Filas: Compró / No Compró
# Columnas: Campaña A / Campaña B
datos_campana <- matrix(c(30, 70,   # Campaña A: 30 compran, 70 no
                          50, 50),  # Campaña B: 50 compran, 50 no
                        nrow = 2,
                        byrow = FALSE)


colnames(datos_campana) <- c("Campaña_A", "Campaña_B")
rownames(datos_campana) <- c("Compró", "No_Compró")
print(datos_campana)

# 2. Hipótesis
# H0 (hipótesis nula) -> Las variables son independientes (La compra NO depende de la campaña).
# H1 (hipótesis alternativa) -> Las variables son dependientes (Una campaña funciona mejor).

# Ejecucion del test:
test_chi <- chisq.test(datos_campana)
print(test_chi)
print(test_chi$expected)

cat("\nConclusión experimento 3:\n")
cat("Podemos concluir con una seguridad estadística mayor a 95% que el éxito de las ventas",
    "depende del tipo de campaña mail utilizado.  La Campaña B es más efectiva que la A,  ",
    "convirtiendo al 50% frente al 30% de la A. Recomendamos retirar la Campaña A (\"Descuento",
    "Agresivo\") y centrar la inversión en la B (\"Novedades\") ya que genera un volumen de", 
    "clientes muy superior al azar.\n")

