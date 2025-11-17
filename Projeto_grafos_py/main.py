import networkx as nx
import random
import math
import time
import matplotlib.pyplot as plt

def gerar_grafo(num_nos=12, conexoes=0.3):
    G = nx.Graph()
    for i in range(num_nos):
        G.add_node(i, pos=(random.randint(0, 20), random.randint(0, 20)))
    for i in G.nodes():
        for j in G.nodes():
            if i < j and random.random() < conexoes:
                x1, y1 = G.nodes[i]['pos']
                x2, y2 = G.nodes[j]['pos']
                G.add_edge(i, j, weight=round(math.hypot(x1 - x2, y1 - y2), 2))
    if not nx.is_connected(G):
        componentes = list(nx.connected_components(G))
        for i in range(len(componentes)-1):
            a = list(componentes[i])[0]
            b = list(componentes[i+1])[0]
            G.add_edge(a, b, weight=random.randint(1,10))
    return G

def rota_dijkstra(G, pontos, deposito):
    atual, rota, dist = deposito, [deposito], 0
    for p in pontos:
        caminho = nx.shortest_path(G, atual, p, weight='weight')
        dist += nx.shortest_path_length(G, atual, p, weight='weight')
        rota += caminho[1:]
        atual = p
    rota += nx.shortest_path(G, atual, deposito, weight='weight')[1:]
    dist += nx.shortest_path_length(G, atual, deposito, weight='weight')
    return rota, dist

def heur(u, v, G):
    x1, y1 = G.nodes[u]['pos']; x2, y2 = G.nodes[v]['pos']
    return math.hypot(x1 - x2, y1 - y2)

def rota_astar(G, pontos, deposito):
    atual, rota, dist = deposito, [deposito], 0
    for p in pontos:
        caminho = nx.astar_path(G, atual, p, heuristic=lambda u,v: heur(u,v,G), weight='weight')
        dist += nx.path_weight(G, caminho, weight='weight')
        rota += caminho[1:]
        atual = p
    caminho = nx.astar_path(G, atual, deposito, heuristic=lambda u,v: heur(u,v,G), weight='weight')
    dist += nx.path_weight(G, caminho, weight='weight')
    rota += caminho[1:]
    return rota, dist

def rota_aleatoria(G, pontos, deposito):
    ordem = pontos[:]; random.shuffle(ordem)
    rota = [deposito] + ordem + [deposito]; dist = 0
    for i in range(len(rota)-1):
        dist += nx.shortest_path_length(G, rota[i], rota[i+1], weight='weight')
    return rota, dist


def main():
    G = gerar_grafo()
    deposito = random.choice(list(G.nodes()))
    pontos = random.sample(list(G.nodes()), 5)
    print(f"Depósito: {deposito}\nPontos: {pontos}\n")

    resultados = []
    for nome, func in [("Dijkstra", rota_dijkstra), ("A*", rota_astar), ("Aleatória", rota_aleatoria)]:
        inicio = time.time()
        rota, dist = func(G, pontos, deposito)
        tempo = time.time() - inicio
        resultados.append((nome, dist, tempo))
        print(f"{nome:10s} | Distância: {dist:7.2f} | Tempo: {tempo:.5f}s")

    melhor = min(resultados, key=lambda x: x[1])
    print(f"\nMelhor rota: {melhor[0]}")


    pos = nx.get_node_attributes(G, 'pos')
    nx.draw(G, pos, with_labels=True, node_color='lightgray', node_size=400)
    if melhor[0] == "Dijkstra":
        rota, _ = rota_dijkstra(G, pontos, deposito)
    elif melhor[0] == "A*":
        rota, _ = rota_astar(G, pontos, deposito)
    else:
        rota, _ = rota_aleatoria(G, pontos, deposito)
    edges = list(zip(rota[:-1], rota[1:]))
    nx.draw_networkx_edges(G, pos, edgelist=edges, edge_color='red', width=2)
    plt.title(f"Rota {melhor[0]} - Distância: {melhor[1]:.2f}")
    plt.show()

if __name__ == "__main__":
    main()
