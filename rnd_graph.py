# On créé n noeuds 
# Chaque noeud a une probabilité p de se connecter avec un autre

import networkx as nx

# Nombre de noeuds
n = 10000 

# Pour p allant de 0.01 à 0.99 avec un pas de 0.01, on crée un graphe aléatoire avec n noeuds et une probabilité p de connexion entre chaque paire de noeuds
for p in range(1, 100, 1):
    G = nx.erdos_renyi_graph(n, p/100)
    taille_max = max((len(composante) for composante in nx.connected_components(G)),default=0)
    print(taille_max)

# Remarque : tous les noeuds sont connectés même avec la probabilité la plus faible (0.01)