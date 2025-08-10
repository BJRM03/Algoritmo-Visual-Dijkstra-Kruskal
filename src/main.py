import matplotlib.pyplot as plt
import networkx as nx
from grafo import Grafo
from dijkstra import dijkstra
from kruskal import kruskal

def mostrar_grafo(G, titulo, camino=None, color_camino='green'):
    """
    Dibuja el grafo y resalta un camino si se pasa como argumento.
    """
    pos = nx.spring_layout(G)  # Layout del grafo
    nx.draw(G, pos, with_labels=True, node_color='skyblue', node_size=1500, font_size=12)

    # Mostrar etiquetas de peso
    labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

    # Si hay un camino, resaltarlo
    if camino and len(camino) > 1:
        edges_camino = [(camino[i], camino[i+1]) for i in range(len(camino)-1)]
        nx.draw_networkx_edges(G, pos, edgelist=edges_camino, width=3, edge_color=color_camino)

    plt.title(titulo)
    plt.show()

if __name__ == "__main__":
    # Crear grafo
    g = Grafo()
    g.agregar_arista('A', 'B', 4)
    g.agregar_arista('A', 'C', 2)
    g.agregar_arista('B', 'C', 5)
    g.agregar_arista('B', 'D', 10)
    g.agregar_arista('C', 'D', 3)
    G = g.obtener_grafo()

    # Guardar grafo en archivo GML para usarlo en visualizador.py
    nx.write_gml(G, "src/grafo.gml")

    # Mostrar grafo original
    mostrar_grafo(G, "Grafo Original")

    # Ejecutar Dijkstra
    distancias, rutas = dijkstra(G, 'A')
    print("📌 Dijkstra desde A")
    for nodo, distancia in distancias.items():
        print(f"Distancia a {nodo}: {distancia} - Ruta: {rutas[nodo]}")

    # Mostrar visualmente el camino más corto de A a D
    mostrar_grafo(G, "Dijkstra: Camino más corto A → D", rutas['D'], color_camino='green')

    # Ejecutar Kruskal
    mst = kruskal(G)
    print("\n📌 Árbol de Expansión Mínima (Kruskal)")
    for arista in mst.edges(data=True):
        print(arista)

    # Mostrar MST visualmente
    mostrar_grafo(mst, "Árbol de Expansión Mínima - Kruskal", color_camino='red')
