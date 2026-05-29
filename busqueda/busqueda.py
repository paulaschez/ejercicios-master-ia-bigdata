from collections import deque
import heapq
import networkx as nx
import matplotlib.pyplot as plt
import time
from datos_sevilla import grafo_sevilla, heuristica_distancia_euclidea


def main():

    # crear_grafico(ruta_euclidea)
    print("DFS: ", dfs(grafo_sevilla, "IES Punta del Verde", "Estadio La Cartuja"))
    print("BFS: ", bfs(grafo_sevilla, "IES Punta del Verde", "Estadio La Cartuja"))
    print(
        "Busqueda coste uniforme",
        busqueda_uniforme(grafo_sevilla, "IES Punta del Verde", "Estadio La Cartuja"),
    )
    print(
        "Greedy Best First Search: ",
        greedy_best_first(
            grafo_sevilla,
            "IES Punta del Verde",
            "Estadio La Cartuja",
            heuristica_distancia_euclidea,
        ),
    )
    print(
        "A*: ",
        a_estrella(
            grafo_sevilla,
            "IES Punta del Verde",
            "Estadio La Cartuja",
            heuristica_distancia_euclidea,
        ),
    )


def crear_grafico(ruta_euclidea):

    G = nx.Graph()
    # Crear grafo con networkx
    for source_node, neighbors_with_weights in ruta_euclidea.items():
        G.add_node(source_node)
        for target_node, weight in neighbors_with_weights.items():
            G.add_edge(source_node, target_node, weight=weight)

    plt.figure(figsize=(18, 14))
    pos = nx.spring_layout(G, k=0.5, iterations=50, seed=42)
    # Dibujar los nodos
    nx.draw_networkx_nodes(
        G, pos, node_size=2500, node_color="skyblue", edgecolors="gray"
    )

    # Dibujar las aristas
    nx.draw_networkx_edges(G, pos, width=1.5, alpha=0.7, edge_color="darkgray")

    # Dibujar las etiquetas de los nodos (nombres de los lugares)
    nx.draw_networkx_labels(G, pos, font_size=10, font_weight="bold")

    # Dibujar las etiquetas de las aristas (distancias/pesos)
    edge_labels = nx.get_edge_attributes(G, "weight")
    nx.draw_networkx_edge_labels(
        G, pos, edge_labels=edge_labels, font_color="red", font_size=8
    )

    plt.title("Grafo de Lugares de Sevilla con Distancias Euclídeas", size=18)
    plt.axis("off")  # Ocultar los ejes de matplotlib
    plt.tight_layout()  # Ajustar el layout para evitar superposiciones
    plt.savefig("grafo_sevilla_lugares.png")  # Guardar la imagen en un archivo
    plt.show()  # Mostrar la imagen


def dfs(grafo, inicio, meta):

    visitados = set()
    pila = [inicio]
    padre = {inicio: None}
    nodos_explorados = 0
    start_time = time.time()

    while pila:
        nodo = pila.pop()
        if nodo not in visitados:
            nodos_explorados += 1
            visitados.add(nodo)

            # Si se encuentra la meta
            if nodo == meta:
                # reconstruir el camino
                camino = reconstruir_camino(nodo, padre)

                # calcular el coste total del camino
                costo_total = 0
                for i in range(len(camino) - 1):
                    actual = camino[i]
                    siguiente = camino[i + 1]
                    costo_total += grafo[actual][siguiente]

                end_time = time.time()
                tiempo = (end_time - start_time) * 1000

                return {
                    "Camino": camino,
                    "Coste total": costo_total,
                    "Nodos explorados": nodos_explorados,
                    "Tiempo (ms)": tiempo,
                }

            # añadimos vecinos (reverso para seguir el mismo orden)
            for vecino in reversed(list(grafo[nodo].keys())):
                if vecino not in visitados:
                    padre[vecino] = nodo  # guarda desde qué nodo se accedió
                    pila.append(vecino)

    # si no encuentra camino
    end_time = time.time()
    tiempo = (end_time - start_time) * 1000

    return {
        "Camino": None,
        "Coste total": float("inf"),
        "Nodos explorados": nodos_explorados,
        "Tiempo (ms)": tiempo,
    }


def bfs(grafo, inicio, meta):

    visitados = {inicio}
    cola = deque([inicio])
    padre = {inicio: None}
    nodos_explorados = 0
    start_time = time.time()

    while cola:
        nodo = cola.popleft()
        nodos_explorados += 1

        # Si se encuentra la meta se detiene la búsqueda
        if nodo == meta:
            # reconstruir el camino
            camino = reconstruir_camino(nodo, padre)

            # calcular el costo del camino
            costo_total = 0
            for i in range(len(camino) - 1):
                actual = camino[i]
                siguiente = camino[i + 1]
                costo_total += grafo[actual][siguiente]

            end_time = time.time()
            tiempo = (end_time - start_time) * 1000

            return {
                "Camino": camino,
                "Coste total": costo_total,
                "Nodos explorados": nodos_explorados,
                "Tiempo (ms)": tiempo,
            }

        for vecino in grafo[nodo]:
            if vecino not in visitados:
                visitados.add(vecino)
                padre[vecino] = nodo
                cola.append(vecino)

    # si no se encuentra un camino
    end_time = time.time()
    tiempo = (end_time - start_time) * 1000

    return {
        "Camino": None,
        "Coste total": float("inf"),
        "Nodos explorados": nodos_explorados,
        "Tiempo (ms)": tiempo,
    }


def busqueda_uniforme(grafo, inicio, meta):
    visitados = set()
    padre = {inicio: None}
    costos = {inicio: 0}
    cola = []
    heapq.heappush(cola, (0, inicio))  # Se utiliza la libreria porque es más eficiente
    nodos_explorados = 0

    start_time = time.time()

    while cola:
        # Busca el nodo con menor costo acumulado

        costo_actual, nodo = heapq.heappop(cola)
        nodos_explorados += 1

        # Si se encuentra la meta, se reconstruye el camino
        if nodo == meta:
            camino = reconstruir_camino(nodo, padre)

            end_time = time.time()
            tiempo = (end_time - start_time) * 1000

            return {
                "Camino": camino,
                "Coste total": costo_actual,
                "Nodos explorados": nodos_explorados,
                "Tiempo (ms)": tiempo,
            }

        # Si el nodo ya se ha visitado salimos del bucle, sino, se añade a la cola
        if nodo in visitados:
            continue
        visitados.add(nodo)

        # Por cada nodo se recorren sus vecinos
        for vecino, costo in grafo[nodo].items():
            nuevo_costo = (
                costo_actual + costo
            )  # Calcula el costo desde el inicio hasta el nodo
            if (
                vecino not in costos or nuevo_costo < costos[vecino]
            ):  # Si existía un coste conocido para ese nodo o hay un camino más barato hacia él
                costos[vecino] = nuevo_costo  # Se añade o actualiza el coste acumulado
                padre[vecino] = nodo  # Se registra desde dónde se llegó al nodo
                heapq.heappush(
                    cola, (nuevo_costo, vecino)
                )  # Se añade para procesarlo posteriormente

    # si no se encuentra un camino
    end_time = time.time()
    tiempo = (end_time - start_time) * 1000

    return {
        "Camino": None,
        "Coste total": float("inf"),
        "Nodos explorados": nodos_explorados,
        "Tiempo (ms)": tiempo,
    }


def greedy_best_first(grafo, inicio, meta, heuristica):
    visitados = set()
    padre = {inicio: None}
    cola = []
    heapq.heappush(cola, (heuristica[inicio], inicio))
    nodos_explorados = 0

    start_time = time.time()

    while cola:
        # Saca el nodo con menor heurística (prioridad = h(n))
        _, nodo = heapq.heappop(cola)

        nodos_explorados += 1

        if nodo == meta:
            # reconstruir camino
            camino = reconstruir_camino(nodo, padre)

            # Calcula el costo del camino
            costo_total = 0
            for i in range(len(camino) - 1):
                actual = camino[i]
                siguiente = camino[i + 1]
                costo_total += grafo[actual][siguiente]

            end_time = time.time()
            tiempo = (end_time - start_time) * 1000

            return {
                "Camino": camino,
                "Coste total": costo_total,
                "Nodos explorados": nodos_explorados,
                "Tiempo (ms)": tiempo,
            }

        if nodo in visitados:
            continue
        visitados.add(nodo)

        for vecino in grafo[nodo]:
            if vecino not in visitados:
                padre[vecino] = nodo
                heapq.heappush(cola, (heuristica[vecino], vecino))

    # si no se encuentra un camino
    end_time = time.time()
    tiempo = (end_time - start_time) * 1000

    return {
        "Camino": None,
        "Coste total": float("inf"),
        "Nodos explorados": nodos_explorados,
        "Tiempo (s)": tiempo,
    }


def a_estrella(grafo, inicio, meta, heuristica):
    costo_g = {inicio: 0}

    cola = []
    heapq.heappush(
        cola, (heuristica[inicio], inicio)
    )  # f_score inicial es solo h(inicio) ya que g(inicio) es 0

    padre = {inicio: None}  # Para reconstruir el camino

    visitados = set()
    nodos_explorados = 0

    start_time = time.time()

    while cola:
        _, nodo = heapq.heappop(cola)

        nodos_explorados += 1

        if nodo in visitados:
            continue
        visitados.add(nodo)

        if nodo == meta:
            camino = reconstruir_camino(nodo, padre)
            costo_total = costo_g[meta]

            end_time = time.time()
            tiempo = (end_time - start_time) * 1000

            return {
                "Camino": camino,
                "Coste total": costo_total,
                "Nodos explorados": nodos_explorados,
                "Tiempo (ms)": tiempo,
            }

        # Explorar vecinos
        for vecino, costo in grafo[nodo].items():
            nuevo_costo_g = costo_g[nodo] + costo

            if vecino not in costo_g or nuevo_costo_g < costo_g[vecino]:
                costo_g[vecino] = nuevo_costo_g
                padre[vecino] = nodo

                f_vecino = nuevo_costo_g + heuristica[vecino]
                heapq.heappush(cola, (f_vecino, vecino))

    end_time = time.time()
    tiempo = (end_time - start_time) * 1000

    return {
        "Camino": None,
        "Coste total": float("inf"),
        "Nodos explorados": nodos_explorados,
        "Tiempo (ms)": tiempo,
    }


def reconstruir_camino(nodo, padre):
    camino = []
    while nodo is not None:
        camino.append(nodo)
        nodo = padre[nodo]
    camino.reverse()

    return camino


if __name__ == "__main__":
    main()
