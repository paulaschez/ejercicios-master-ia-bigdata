# PRÁCTICA: REDUCCIÓN DE DIMENSIONALIDAD MEDIANTE PCA
# ===================================================

# Carga de librerías necesarias
library(tidyverse)
library(corrplot)
library(factoextra)


# Paso 1. Carga e Inspección de Datos
# -----------------------------------

# Cargamos los datos
data("mtcars")
print("--- Primeras filas del dataset ---")
head(mtcars)

# Verificamos los datos nulos y la estructura
print(paste("¿Existen valores nulos?:", any(is.na(mtcars))))
str(mtcars)

# El dataset de mtcars tiene 11 variables técnicas de 32 coches.
# Al ser muchas dimensiones, el PCA ayudará a simplificar el análisis.


# Paso 2. Analisis Exploratorio y Matriz de Correlaciones
# -------------------------------------------------------

# Calculamos la matriz de correlación
matriz_cor <- cor(mtcars)

# Generamos los gráficos para visualizar la matriz
corrplot(matriz_cor, 
         method = "color",       # Cuadrados de color completo
         type = "upper",         # Solo la mitad superior (para no repetir)
         addCoef.col = "black",  # Añade el número de la correlación encima
         tl.col = "black",       # Color de las etiquetas
         diag = FALSE,           # No mostrar la diagonal (que siempre es 1)
         title = "Matriz de Correlación mtcars",
         mar = c(0,0,2,0)       # Margen para que no se corte el título
         )           

print("Conclusion de la matriz de correlacion: ")
print(" Se observan correlaciones muy altas, como por ejemplo, 'cyl' y 'disp' con un 0.9")
# Esto indica redundancia, es decir, hay muchas variables que "cuentan" lo mismo
# Por ello el uso de PCA esta mas que justificado para comprimir la informacion en menos variables


# Paso 3 y 4. Generación del Modelo PCA
# -------------------------------------

# Escalamos con 'scale = TRUE' para que todas las variables tengan
# el mismo peso en el análisis, independientemente de su unidad de medida
modelo_pca <- prcomp(mtcars,
                     scale = TRUE, # Desviacion tipica = 1 (Iguala las varianzas)
                     center = TRUE # Media = 0 (Mueve los datos al origen)
                     )
print("--- Resumen del Modelo PCA ---")
summary(modelo_pca)


# Paso 5. Selección de Componentes (Criterio del Codo)
# ----------------------------------------------------

# Generamos el gráfico de sedimentacion (scree plot)
g_screeplot <- fviz_eig(modelo_pca, addlabels = TRUE, ylim = c(0, 70), 
         main = "Gráfico de Sedimentación de mtcars (Scree Plot)")
print("Conclusión del Gráfico de Sedimentación:")
print("Las dos primeras componentes explican el 84.17% de la varianza total.")
# Tras la PC2 la ganancia de información cae (de 24 % a 5.7%)
# Por ello, decidimos mantener solo los dos primeros componentes (PC1 y PC2)


# Paso 6. Interpretación visual (Biplot)
# --------------------------------------
g_biplot <- fviz_pca_biplot(modelo_pca, repel = TRUE,
                col.var = "firebrick", # Color para las flechas (variables)
                col.ind = "steelblue",  # Color para los puntos (coches)
                title = "Biplot del PCA mtcars")

cat("\n--- Diagnóstico Final del PCA ---")
# 1. Análisis de los Ejes (Dimensiones)
cat("1. PC1 (Eje Horizontal - 60.1%): Define la envergadura y la potencia. 
   Separa los coches por su tamaño y consumo; a la izquierda se agrupan los 
   coches eficientes (mpg) y a la derecha los más pesados y potentes (wt, hp, cyl).\n\n")

cat("2. PC2 (Eje Vertical - 24.1%): Define el perfil deportivo y tecnológico. 
   Coches situados en la parte superior cuentan con más marchas y transmisión manual (gear, am), 
   mientras que la parte inferior se asocia a vehículos con aceleración más lenta (qsec).\n\n")

# 2. Análisis de Vectores (Relaciones entre variables)
cat("3. Correlaciones Positivas: Los vectores de 'hp', 'cyl', 'disp' y 'wt' apuntan 
   en la misma dirección. Esto confirma que están fuertemente correlacionados entre sí; 
   técnicamente existe redundancia porque nos dan información similar sobre la potencia.\n\n")

cat("4. Correlación Negativa: La flecha de 'mpg' (eficiencia) apunta en dirección 
   exactamente opuesta a 'hp' y 'cyl'. Esto valida la relación inversa (correlación negativa) 
   esperada: a mayor potencia, menor es la eficiencia de combustible.\n\n")

# 3. Análisis de Observaciones (Coches)
cat("5. Agrupamiento y Perfiles: El Biplot permite clasificar los modelos visualmente. 
   Coches como el 'Maserati Bora' o 'Ferrari Dino' destacan por su deportividad y potencia 
   (cuadrante superior derecho), mientras que el 'Toyota Corolla' o 'Fiat 128' se sitúan 
   en el extremo de máxima eficiencia y ligereza (izquierda).\n")

# Conclusión:
cat("\nConclusión: Se ha logrado reducir el dataset de 11 variables a solo 2 Componentes 
Principales, manteniendo el 84.17% de la información original. El modelo es óptimo 
para clasificar y entender el mercado automovilístico de 1974 de forma simplificada.")

# Paso Final: Exportación de Gráficos
# ------------------------------------------------------------------------------

# 1. Guardar Correlación
png("1_matriz_correlacion.png", width = 800, height = 800)
corrplot(matriz_cor, 
         method = "color",       
         type = "upper",         
         addCoef.col = "black", 
         tl.col = "black",     
         diag = FALSE,           
         title = "Matriz de Correlación mtcars",
         mar = c(0,0,2,0)      
)      
dev.off()

# 2. Guardar Scree Plot (Codo)
ggsave("2_grafico_codo.png", plot = g_screeplot, width = 8, height = 6, dpi = 300)

# 3. Guardar Biplot
ggsave("3_biplot_final.png", plot = g_biplot, width = 10, height = 8, dpi = 300)
