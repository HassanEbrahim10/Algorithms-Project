from collections import defaultdict
import random
#====================================================
# Prepare the first n points as tuples and handle the empty input case.
#====================================================
def colorPoints(n, points):
    pts = [tuple(p) for p in points[:n]]
    n = len(pts)
    if n == 0:
        return []
#====================================================
# Build the bipartite graph : X-coordinates and Y-coordinates are vertices
#====================================================
    adj = defaultdict(list)        
    ends = []                       
    for i, (x, y) in enumerate(pts):
        a, b = ('x', x), ('y', y)
        ends.append((a, b))
        adj[a].append(i)
        adj[b].append(i)
#====================================================
# Initialize all points as black and calculate the color imbalance
#====================================================
    color = [1] * n                  
    d = {v: sum(color[e] for e in es) for v, es in adj.items()}
    def other(e, v):
        a, b = ends[e]
        return b if a == v else a
#====================================================
# Flip an edge's color and update the imbalance at both endpoints 
#====================================================
    def flip(e):
        c = color[e]
        color[e] = -c
        a, b = ends[e]
        d[a] -= 2 * c
        d[b] -= 2 * c
#====================================================
# Calculate the change in the potential function
#====================================================
    def phi_change(touched, before):
        return sum(abs(d[v]) for v in touched) - before
#====================================================    
# Iteratively improve the coloring using alternating paths
#====================================================
    verts = list(adj)
    progress = True
    while progress:
        progress = False
        for u in verts:
            while abs(d[u]) >= 2:
                s = 1 if d[u] > 0 else -1         
                used = set()
                touched = {u}
                before = abs(d[u])
                v, want = u, s
                while True:
                    e = next((e for e in adj[v]
                              if e not in used and color[e] == want), None)
                    if e is None:
                        raise RuntimeError("no alternating continuation")
                    used.add(e)
                    w = other(e, v)
                    if w not in touched:
                        touched.add(w)
                        before += abs(d[w])
                    flip(e)                        
                    v = w
                    want = -want                
                    if phi_change(touched, before) < 0:
                        break                      
                progress = True
    return ['B' if c == 1 else 'W' for c in color]
#====================================================
# Check the coloring constraints 
# Validate that every horizontal and vertical line has a color difference <= 1
#====================================================
def _valid(points, colors):
    for axis in (0, 1):
        cnt = defaultdict(int)
        for p, c in zip(points, colors):
            cnt[p[axis]] += 1 if c == 'B' else -1
        if any(abs(v) > 1 for v in cnt.values()):
            return False
    return True
#====================================================
# Test the algorithm with random inputs
#====================================================
if __name__ == "__main__":
    random.seed(1)
    for t in range(3000):
        m = random.randint(0, 40)
        g = random.randint(1, 8)
        S = {(random.randint(0, g), random.randint(0, g)) for _ in range(m)}
        P = list(S)
        res = colorPoints(len(P), P)
        assert len(res) == len(P) and _valid(P, res), (P, res)
    print("all random tests passed")
    demo = [(0, 0), (1, 0), (3, 0), (5, 0), (0, 1), (2, 1), (3, 1), (6, 1)]
    print(demo, colorPoints(len(demo), demo))
#====================================================