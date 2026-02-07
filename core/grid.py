W,H = 10,10


# Donne l'id d'une cellule à partir de sa position (r,c)
def id_de_rc(r,c,W=10):
    return r*W + c

# Donne la position (r,c) d'une cellule à partir de son id
def rc_from_id(u, W = 10):
    return (u // W, u%W)

# Construit la topo, cad qui est voisin de qui, pour une grille de WxH (on peut rajouter Z)
def build_grid_topology(W = 10, H = 10):
    adj = {u: [] for u in range(W*H)}

    def inside(r,c):
        return 0 <= r < H and 0 <= c < W
    
    dirs = [(-1,0),(1,0),(0,-1),(0,1)]  # N,S,O,E

    for r in range(H):
        for c in range(W):
            u = r*W+c
            for dr, dc in dirs:
                rr, cc = r+dr, c+dc
                if inside(rr,cc):
                    v = rr*W + cc
                    adj[u].append(v)
    return adj

# Nodes : stockent les infos sur les capteurs (energie, position, etc) 

def build_nodes(W,H,energy_init):
    nodes = {} 
    
    for r in range(H):
        for c in range(W):
            u = r*W + c
            nodes[u] = {
                "active":True,
                "energy": energy_init,
                "tx_cost": 1,
                "pos": (c,r)

            }
    return nodes

# On créé le graph

def topology_to_weigthed_graph(adj_list, default_w = 1.0):
    graph = {u : {} for u in adj_list}
    for u, neighs in adj_list.items():
        for v in neighs:
            graph[u][v] = {
                "w": default_w,
                "loss": 0.0,
                "active": True
            }
    return graph


### Test Console
"""

def printadj(dic):
    for k,v in dic.items():
        print(f"{k}:{v}")

printadj(build_grid_topology())

#Test n2
W, H = 10, 10
adj = build_grid_topology(W, H)
nodes = build_nodes(W, H, 100.0)
graph = topology_to_weigthed_graph(adj, 1.0)

u = 23
print("capteur u:", u, "pos:", nodes[u]["pos"])
print("voisins:", adj[u])

for v in adj[u]:
    print("  lien", u, "->", v, "poids:", graph[u][v]["w"])

"""