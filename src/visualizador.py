import networkx as nx
import matplotlib.pyplot as plt

def visualizar_grafo(ruta_archivo):
    try:
        # Cargar grafo desde el archivo GML
        G = nx.read_gml(ruta_archivo)

        # Dibujar el grafo
        plt.figure(figsize=(10, 8))
        pos = nx.spring_layout(G, seed=42)  # Layout consistente
        nx.draw(
            G, pos,
            with_labels=True,
            node_size=700,
            node_color="skyblue",
            font_size=10,
            font_weight="bold",
            edge_color="gray"
        )

        # Mostrar
        plt.title("Visualización del Grafo")
        plt.show()

    except Exception as e:
        print(f"Error al visualizar el grafo: {e}")

if __name__ == "__main__":
    archivo_gml = "src/grafo.gml"  # Ruta del archivo
    visualizar_grafo(archivo_gml)
