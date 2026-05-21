import random
import math


def generar_vecino(ruta, grafo):
    """
    Genera un "vecino" (ruta válida pero algo diferente a la que se pase por parámetro) cambiando uno de los caminos
    """    
    if len(ruta) < 3: # Rutas muy cortas no permiten modificar el interior
        return ruta.copy()

    # Elige un punto de corte aleatorio en la ruta
    punto_corte = random.randint(0, len(ruta) - 2)
    
    # La parte inicial de la ruta se mantiene
    inicio_sub_ruta = ruta[:punto_corte + 1] # Incluye el nodo en punto_corte

    
    for _ in range(50): # Intenta 50 veces generar una ruta válida desde el punto de corte
        temp_ruta = inicio_sub_ruta.copy()
        actual = temp_ruta[-1] # Nodo de corte
        
        # Guardar los nodos ya usados en temp_ruta para no crear ciclos inmediatos
        visitados_temp = set(temp_ruta)

        es_valido_el_resto = True
        while actual != ruta[-1]: # Mientras llegue al destino final
            vecinos_disponibles = [v for v in grafo.get(actual, {}).keys() if v not in visitados_temp]
            
            if not vecinos_disponibles:
                es_valido_el_resto = False
                break # No se puede continuar desde este punto
            
            siguiente_nodo = random.choice(vecinos_disponibles)
            temp_ruta.append(siguiente_nodo)
            visitados_temp.add(siguiente_nodo)
            actual = siguiente_nodo
        
        if es_valido_el_resto: # Si logra construir una ruta hasta el destino
            return temp_ruta
    
    return ruta.copy() # Si no se puede generar un vecino válido después de 50 intentos, devuelve la original


def ruta_inicial(origen, destino, grafo) -> list:
    """
    Crea y devuelve una ruta inicial aleatoria desde el origen al destino.
    """
    # Intenta generar una ruta hasta un número máximo de intentos
    for _ in range(100): 
        actual = origen
        ruta = [origen]
        visitados = {origen}

        while actual != destino:
            # Filtra vecinos que no han sido visitados en la ruta actual
            vecinos = [v for v in grafo.get(actual, {}).keys() if v not in visitados]
            
            if not vecinos:
                # Si no hay vecinos válidos se reinicia
                break 
            
            actual = random.choice(vecinos)
            ruta.append(actual)
            visitados.add(actual)
        
        if actual == destino: # Si se alcanza el destino
            return ruta
    
    # Si después de 100 intentos no encuentra una ruta lanza un error
    raise Exception("No se pudo generar una ruta inicial válida después de varios intentos.")


def es_ruta_valida(ruta, grafo):
    """
    Verifica que la ruta sea válida, es decir, los puntos estén conectados entre sí para ir desde el origen al destino
    """
    for i in range(len(ruta)-1):
        if ruta[i+1] not in grafo.get(ruta[i], {}):
            return False
    return True

def coste_ruta(ruta, grafo):
    """
    Calcula el coste acumulado de la ruta 
    """
    total = 0
    try:
        for i in range(len(ruta)-1):
            total += grafo[ruta[i]][ruta[i+1]]
    except KeyError:
        return float('inf')  # Por si alguna de las claves no se corresponden
    return total


def hill_climbing(grafo, inicio, meta):
    print(f"--- Algoritmo Hill Climbing ---")

    ruta_actual = ruta_inicial(inicio, meta, grafo)
    coste_actual = coste_ruta(ruta_actual, grafo)

    print(f"Ruta inicial: {ruta_actual}, Coste: {coste_actual}")


    max_iteraciones = 50 # Número de iteraciones  máximo
    for cont in range(max_iteraciones):
        # Genera 10 vecinos y se queda con el de menor coste
        vecinos = [generar_vecino(ruta_actual, grafo) for _ in range(10)]
        mejor_vecino = min(vecinos, key=lambda r: coste_ruta(r, grafo))
       
        coste_vecino = coste_ruta(mejor_vecino, grafo)

        if coste_vecino < coste_actual: # Si el vecino es más óptimo (cuesta menos)
            ruta_actual = mejor_vecino # Actualiza la ruta con la del vecino
            coste_actual = coste_vecino # Actualiza el coste de la ruta actual
            print(f"--- Iteración {cont+1} ---")
            print(f"Vecino más óptimo encontrado. Nuevo coste: {coste_actual}. Ruta: {ruta_actual}\n")
       
        #else:
            #break (si el algoritmo termina cuando en el momento que no encuentra un vecino más óptimo puede quedar atrapado en un óptimo local)
    
    print("\nAlgoritmo Hill Climbing Terminado.")
    print("La ruta final es: ", " -> ".join(ruta_actual))
    print("El coste final es: ", coste_actual)


def simulated_annealing(grafo, inicio, meta):

    print(f"--- Algoritmo Simulated Annealing ---")

    ruta_actual = ruta_inicial(inicio, meta, grafo)
    coste_actual = coste_ruta(ruta_actual, grafo)

    # Mejor ruta encontrada durante el proceso
    mejor_ruta = ruta_actual.copy()
    mejor_coste = coste_actual

    # Parámetros del algoritmo
    T = 1000 # Temp inicial
    T_min = 0.01 # Temp minima
    alpha = 0.995 # Factor de enfriamiento (cuanto mayor es explora más movimientos "malos")

    iteracion = 0

    while T > T_min: # Sigue "enfriándose" hasta que se alcanza la temperatura mínima
        iteracion += 1

        vecino = generar_vecino(ruta_actual, grafo)
        coste_vecino = coste_ruta(vecino, grafo)

        delta = coste_vecino - coste_actual

        if delta < 0: # Si es menor que 0 la ruta es mejor
            ruta_actual = vecino
            coste_actual = coste_vecino
        else: # Si es peor, se acepta con cierta probabilidad
            probabilidad = math.exp(-delta/T) # A mayor temperatura (prob ≈ 1) puede aceptar "malas" soluciones
                                              # Por ello, a mayor iteraciones, menor temperatura, y prácticamente no acepta "malas" soluciones
            if random.random() < probabilidad:
                ruta_actual = vecino
                coste_actual = coste_vecino

            
        
        if coste_actual < mejor_coste: # A pesar de que pueda aceptar soluciones "malas" siempre guarda la mejor 
            mejor_ruta = ruta_actual.copy()
            mejor_coste = coste_actual

        if iteracion % 100 == 0: # Muestra el prograso cada 100 iteraciones
            print(f"[Iteración {iteracion}] T={T:.4f} | Coste actual={coste_actual} | Mejor coste={mejor_coste}")

        
        T *= alpha # Se enfría la temperatura con cada iteración

    
    print("\nAlgoritmo Simulated Annealing Terminado.")
    print("La ruta final es: ", " -> ".join(mejor_ruta))
    print("El coste final es: ", mejor_coste)

    


def main():
    grafo = {
        "IES Punta del Verde":{
            "Estadio Benito Villamarín": 685,
            "Pabellón de México": 1600
            },
        "Estadio Benito Villamarín": {
            "IES Punta del Verde": 685,
            "Hospital Virgen del Rocío": 546
            },
        "Pabellón de México": {
            "IES Punta del Verde": 1600,
            "Hospital Virgen del Rocío": 1110,
            "Plaza de España": 891,
            "Palacio de San Telmo": 1240
            },
        "Palacio de San Telmo": {
            "Pabellón de México": 1240,
            "Plaza de Cuba": 379,
            "Puente de Triana": 1000,
            "Plaza de España": 697
            },
        "Plaza de Cuba": {
            "Parque de los Príncipes": 732,
            "Palacio de San Telmo": 379
            },
        "Estadio La Cartuja": { # Corregido sin espacio final
            "Torre Sevilla": 2940,
            "Puente de la Barqueta": 1540,
            "Glorieta Olímpica": 1460
            },
        "Puente de la Barqueta": {
            "Estadio La Cartuja": 1540, # Corregido
            "Malandar": 699,
            "Parlamento de Andalucía": 790
            },
        "Puente de Triana":{
            "Palacio de San Telmo": 1000,
            "Plaza de Armas": 580,
            "Torre Sevilla": 890
            },
        "Parque de los Príncipes": {
            "Plaza de Cuba": 732,
            "Torre Sevilla": 1720
            },
        "Torre Sevilla": {
            "Parque de los Príncipes": 1720,
            "Puente de Triana": 890,
            "Estadio La Cartuja": 2940 # Corregido
            },
        "Plaza de Armas": {
            "Malandar": 799,
            "Puente de Triana": 580
            },
        "Hospital Virgen del Rocío": {
            "Avenida de la paz": 1290,
            "Pabellón de México": 1110,
            "Estadio Benito Villamarín": 546
            },
        "Plaza de España": {
            "Sta. Justa": 1930,
            "Pabellón de México": 891,
            "Palacio de San Telmo": 697
            },
        "Nervión Plaza": {
            "Sta. Justa": 871,
            "Avenida de la paz": 1660
            },
        "Sta. Justa": {
            "Nervión Plaza": 871,
            "Plaza de España": 1930,
            "Pandora": 1810,
            "Parlamento de Andalucía": 790
            },
        "Parlamento de Andalucía": {
            "Sta. Justa": 790,
            "Pandora": 2320,
            "Puente de la Barqueta": 790
            },
        "Glorieta Olímpica": {
            "Pandora": 2480,
            "Estadio La Cartuja": 1460 # Corregido
            },
        "Avenida de la paz": {
            "Hospital Virgen del Rocío": 1290,
            "Nervión Plaza": 1660
            },
        "Pandora": {
            "Sta. Justa": 1810,
            "Parlamento de Andalucía": 2320,
            "Glorieta Olímpica": 2480
            },
        "Malandar": {
            "Plaza de Armas": 799,
            "Puente de la Barqueta": 699
            }
        }
    
    nodo_inicio = "IES Punta del Verde"
    nodo_objetivo = "Estadio La Cartuja" 
    # Se han implementado los dos algoritmos porque utilizan las mismas funciones (generar_vecino, ruta_inicial, coste_ruta)
    hill_climbing(grafo, nodo_inicio, nodo_objetivo)
    simulated_annealing(grafo, nodo_inicio, nodo_objetivo)



if __name__ == "__main__":
    main()
