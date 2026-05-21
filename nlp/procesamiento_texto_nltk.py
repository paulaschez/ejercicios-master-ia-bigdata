import re
import string
from collections import Counter
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import sent_tokenize
from nltk.stem import SnowballStemmer
from nltk.util import ngrams
import spacy

nltk.download('punkt')
nltk.download('stopwords')
nltk.download('punkt_tab')

def text_analysis(file_path):

    # Paso 1: Carga y Normalización Inicial:
    # ------------------------------------------------
    print("\nPaso 1: Carga y normalización inicial:")

    # 1. Cargamos el texto
    with open(file_path, 'r', encoding='utf-8') as file:
        raw_text = file.read()



    # 2. Contamos las mayúsculas (antes de normalizar)
    # Usamos una expresión regular para buscar las palabras enteras en mayusc de más de una letra
    upper_words = re.findall(r'\b[A-ZÁÉÍÓÚÑ]{2,}\b', raw_text)
    upper_count = len(upper_words)

    # 3. Encontramos las tres palabras mayúsculas que más se repiten mediante Counter
    upper_frecuency = Counter(upper_words).most_common(3)

    print(f"Total de mayúsculas: {upper_count}")
    print(f"Las 3 palabras en mayúsculas que más se repiten: {upper_frecuency}")

    # 4. Normalizamos a minúsculas
    lower_text = raw_text.lower() 

    # Paso 2: Análisis Cuantitativo
    # -----------------------------
    print("\nPaso 2: Análisis cuantitativo:")

    # 1. Contamos las palabras totales mediante una expresión regular
    raw_words = re.findall(r'\b[a-záéíóúñ]+\b', lower_text)
    total_words = len(raw_words)
    print(f"Total de palabras: {total_words}")

    # 2. Buscamos las stopwords más frecuentes 
    stop_words_es = set(stopwords.words('spanish'))

    # Filtramos y contamos las stopwords
    stopwords_found= [word for word in raw_words if word in stop_words_es]

    stopwords_count = len(stopwords_found)
    stopwords_frequency = Counter(stopwords_found).most_common(3)

    print(f"Total de stopwords: {stopwords_count}")
    print(f"Las 3 stopwords más frecuentes: {stopwords_frequency}")

    # 3. Contamos los signos de puntuación, interrogación y exclamación
    # Juntamos tanto los signos tipicos (de string.punctuation) con los de apertura en español  ¿¡
    punctuation_marks = string.punctuation + '¡¿'
    punctuation_count = sum(1 for char in raw_text if char in punctuation_marks)
    question_count = sum(1 for char in raw_text if char in '¿?')
    exclamation_count = sum(1 for char in raw_text if char in '¡!')

    print(f"Total de signos de puntuación: {punctuation_count}")
    print(f"Total de signos de interrogación: {question_count}")
    print(f"Total de signos de exclamación: {exclamation_count}")

    # 4. Contamos los números y cuál es el num más grande
    # Buscamos las secuencuas de dígitos
    numbers_found = re.findall(r'\b\d+\b', raw_text)
    count_numbers = len(numbers_found)
    # Convertimos a entero para ver cuál es el mayor
    greatest_number = max([int(n) for n in numbers_found]) if numbers_found else None

    print(f"Total de números: {count_numbers}")
    print(f"El número más grande es: {greatest_number}")

    # Paso 3: Tokenización y Filtrado
    # -------------------------------
    print("\nPaso 3: Tokenización y filtrado:")

    # 1. Tokenizamos el texto normalizado
    tokens = nltk.word_tokenize(lower_text, language='spanish')

    # 2, Filtramos las palabras de las stopwords y signos 
    semantic_tokens = [word for word in tokens if word.isalpha() and word not in stop_words_es]
    count_semantic_tokens = len(semantic_tokens)
    print(f"Palabras tras el limpiado (contenido semántico): {count_semantic_tokens}")

    # 3. Obtenemos las 20 palabras que más se repiten
    words_frequency = Counter(semantic_tokens).most_common(20)
    print(f"20 palabras más frecuentes:\n{words_frequency}")

    # Paso 4: Análisis Morfológico y Lematización
    # -------------------------------------------
    print("\nPaso 4: Análisis morfológico y lematización")

    # 1. Stemming: Identificamos las raíces
    stemmer = SnowballStemmer('spanish')
    roots = [stemmer.stem(word) for word in semantic_tokens]

    # Vemos cuáles son las 5 raíces más frecuentes
    roots_frequency = Counter(roots).most_common(5)
    print(f"Las 5 raíces más frecuentes: {roots_frequency}")

    # 2. Lematización (obtenemos los verbos) y Pos tagging (obtenemos los adjetivos)
    # Cargamos el modelo de lenguaje en español
    nlp = spacy.load("es_core_news_sm")

    # Como spaCy necesita el contexto de la frase para no equivocarse, 
    # le pasamos el texto completo.
    doc = nlp(raw_text)

    verbs = []
    adjectives = []

    for token in doc: 
        # Nos aseguramos de que sea una palabra y no una stopword
        if token.is_alpha and token.text.lower() not in stop_words_es:
            if token.pos_ == "VERB":
                verbs.append(token.lemma_.lower())
            elif token.pos_ == "ADJ":
                adjectives.append(token.lemma_.lower())

    verb_frequency = Counter(verbs).most_common(5)
    adjective_frequency = Counter(adjectives).most_common(5)

    print(f"Los 5 verbos más frecuentes (lematizados): {verb_frequency}")
    print(f"Los 5 adjetivos más frecuentes (lematizados): {adjective_frequency}")

    # Paso 5: Análisis de N-gramas
    # -----------------------------
    print("\nPaso 5: Análisis de N-gramas:")

    # Generamos bigramas y trigramas ( 2 y 3 palabras) y vemos su frecuencia
    bigrams = list(ngrams(semantic_tokens, 2))
    trigrams = list(ngrams(semantic_tokens, 3))

    bigram_frequency = Counter(bigrams).most_common(5)
    trigram_frequency = Counter(trigrams).most_common(5)

    print(f"Los 5 bigramas más frecuentes:\n{bigram_frequency}")
    print(f"Los 5 trigramas más frecuentes:\n{trigram_frequency}")


    # Conteo de frases (Comparación de métodos)
    # -----------------------------------------
    print("\nConteo de frases (Comparación de métodos):")

    # Método 1: NLTK (sent_tokenize)
    # Utiliza reglas de puntuación y un modelo estadístico básico para cortar frases.
    nltk_phrases = sent_tokenize(raw_text, language='spanish')
    count_nlkt_phrases = len(nltk_phrases)

    # Método 2: spaCy (doc.sents)
    # spaCy usa análisis sintáctico (árboles de dependencias) para saber dónde acaba una oración real.
    spacy_phrases = list(doc.sents)
    count_spacy_phrases = len(spacy_phrases)

    print(f"Número de frases según NLTK: {count_nlkt_phrases}")
    print(f"Número de frases según spaCy: {count_spacy_phrases}")



def main():
    text_analysis('texto1.txt')


if __name__ == "__main__":
    main()
