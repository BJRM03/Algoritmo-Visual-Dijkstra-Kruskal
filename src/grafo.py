import networkx as nx

class Grafo:
    def __init__(self):
        self.G = nx.Graph()

    def agregar_arista(self, nodo1, nodo2, peso):
        self.G.add_edge(nodo1, nodo2, weight=peso)

    def obtener_grafo(self):
        return self.G
