import networkx as nx

def kruskal(grafo):
    """
    Aplica el algoritmo de Kruskal y devuelve el árbol de expansión mínima.
    """
    return nx.minimum_spanning_tree(grafo, weight='weight')
