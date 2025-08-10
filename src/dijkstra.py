import networkx as nx

def dijkstra(grafo, origen):
    """
    Aplica el algoritmo de Dijkstra y devuelve las distancias mínimas.
    """
    return nx.single_source_dijkstra(grafo, origen, weight='weight')
