# Laboratorio de Algoritmos - IA & Big Data 

Este repositorio sirve como un **laboratorio de pruebas y recopilatorio de algoritmos** donde exploro, implemento y optimizo conceptos fundamentales de Ciencias de la Computación, Inteligencia Artificial y Análisis Estadístico.

El código está estructurado de forma modular y abarca desde algoritmos clásicos de búsqueda en grafos hasta técnicas de Visión por Computadora y Procesamiento de Lenguaje Natural (NLP)

---

## Estructura del Laboratorio

El repositorio está dividido en cuatro áreas principales de conocimiento:

### 1. Búsqueda y Optimización en Grafos (`/busqueda`)

Implementación de algoritmos de navegación espacial utilizando un grafo real de las calles y monumentos de Sevilla. 

- **Búsqueda Ciega e Informada** (`busqueda.py`): Implementación desde cero de DFS, BFS, Búsqueda de Coste Uniforme, Greedy Best-First y A* (A-Estrella) utilizando distancias euclídeas como heurística.

- **Búsqueda Local** (`busqueda_local.py`): Algoritmos de optimización estocástica (*Hill Climbing* y *Simulated Annealing* / Recocido Simulado) para encontrar rutas subóptimas evadiendo mínimos locales mediante control de temperatura matemática.

### 2. Inferencia y Estadística Clásica (`/estadistica`)
Scripts desarrollados en **R** para la fundamentación matemática del modelado de datos:

- **Análisis de Componentes Principales (PCA)**: Reducción de dimensionalidad matemática sobre el dataset `mtcars`, incluyendo cálculo de la matriz de correlación, gráfico de codo (Scree plot) y visualización en Biplot.

- **Contraste de Hipótesis**: Pruebas de significancia estadística aplicadas a casos de estudio hipotéticos, evaluando p-valores para la toma de decisiones informadas.

### 3. Procesamiento de Lenguaje Natural (`/nlp`)
Pipeline en Python para la extracción estructurada de información a partir de texto libre:

- **Análisis Léxico y Morfológico**: Uso de expresiones regulares (Regex) y `NLTK` para tokenización, eliminación de *stopwords*, extracción de raíces (*Stemming*) y análisis de N-gramas.

- **Lematización y POS Tagging**: Implementación del modelo en español de `spaCy` para identificar y aislar semánticamente verbos y adjetivos, incluyendo una evaluación comparativa de la segmentación de frases entre ambas librerías.

### 4. Visión por Computadora (OCR) (`/vision`)
Script de extracción de texto a partir de imágenes complejas (línea temporal de eventos del Apollo 11):

- **Preprocesamiento con OpenCV (`cv2`)**: Aplicación de filtros de escala de grises, umbralización (OTSU), máscaras de enfoque (*sharpening*) y erosión morfológica para limpiar el ruido de la imagen y optimizar la lectura.

- **Extracción Óptica de Caracteres (OCR)**: Uso de `PyTesseract` para detectar y extraer el texto incrustado, formateo de cadenas con expresiones regulares y exportación de los datos resultantes a un formato tabular (CSV) estructurado mediante `pandas`.

---

## Stack Tecnológico

- **Lenguajes:** Python 3.x, R

- **Estructuras y Algoritmia**: `heapq`, `collections.deque`, `NetworkX` (Generación de grafos topológicos)

- **Estadística y Datos**: `ggplot2`, funciones nativas de R para álgebra lineal (PCA, eigenvalores)

- **IA y Machine Learning**: `NLTK`, `spaCy`, `PyTesseract` (OpenCV)

---

**Autora:** Paula Sánchez Vélez · [@paulaschez](https://github.com/paulaschez)


> Ejercicios realizados durante el Curso de Especialización en 
> Inteligencia Artificial y Big Data (IES Punta del Verde, 2025-2026).