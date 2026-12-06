import math
inp = open('input.txt').read().split('\n')
inp.remove('')

adj = {}
for i in range(len(inp)):
    x, nbrs = inp[i].split('-')
    x = int(x)
    nbrs = set(map(int, nbrs.split(',')))
    if x not in adj:
        adj[x] = set()
    for nbr in nbrs:
        adj[x].add(nbr)
        if nbr not in adj:
            adj[nbr] = set()
        adj[nbr].add(x)

#for i in adj:
#    print(i, adj[i])
n = int(math.sqrt(len(adj)))
grid = [[0]*n for i in range(n)]

grid[0][0] = [x for x in adj.keys() if len(adj[x]) == 2][0]
seen=set() ; seen.add(grid[0][0])

# top row
for i in range(1):
    for j in range(1, n):
        cur = grid[i][j-1]
        for nbr in adj[cur]:
            if nbr not in seen:
#                print(nbr, len(adj[nbr]))
                if len(adj[nbr]) in {2,3}:
                    grid[i][j] = nbr
                    seen.add(nbr)
#                    for g in grid:
#                        print(g)
                    break
# left col
for i in range(1, n):
    for j in range(1):
        cur = grid[i-1][j]
        for nbr in adj[cur]:
            if nbr not in seen:
                if len(adj[nbr]) in {2,3}:
                    grid[i][j] = nbr
                    seen.add(nbr)
#                    for g in grid:
#                        print(g)
                    break
# rest <- f(top, left)
for i in range(1, n):
    for j in range(1, n):
        top = grid[i-1][j]
        left = grid[i][j-1]
        nbr, = adj[top] & adj[left] - seen
#        print(nbr)
        grid[i][j] = nbr
        seen.add(nbr)
#        for g in grid:
#            print(g)
        if i == j == int(n/2):
            print(grid[i][j])
#        break

grids = []
g = grid
# 4 rotations x 2 flips = 4 (transpose + flip) x 2 flips
for e in range(4):
    grids.append(g)
    grids.append([row[::-1] for row in g])
    
    g = [[g[j][i] for j in range(n)] for i in range(n)]
    g = [row[::-1] for row in g]


p1 = (47, 30)
p2 = (29, 59)
diff = (p2[0]-p1[0], p2[1]-p1[1])
for g in grids:

    gp1 = [(i, g[i].index(1)) for i in range(n) if 1 in g[i]][0]
    gp2 = [(i, g[i].index(2)) for i in range(n) if 2 in g[i]][0]
    gdiff = (gp2[0]-gp1[0], gp2[1]-gp1[1])

    if gdiff == diff:
        gp2026 = [(i, g[i].index(2026)) for i in range(n) if 2026 in g[i]][0]
        relx, rely = p1[0] - gp1[0], p1[1] - gp1[1]
        p2026 = gp2026[0] + relx, gp2026[1] + rely
        print(f"{p2026[0]},{p2026[1]}")
        break
