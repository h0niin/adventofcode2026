mapp = open("input.txt").readlines()
ans = 0

for i in range(len(mapp)):
    for j in range(len(mapp)):
        if mapp[i][j] == '#':
            d=1
            while d < min(len(mapp)-i, len(mapp)-j):
                if mapp[i][j+d]==mapp[i+d][j]==mapp[i+d][j+d]=='#':
                    ans += 1
                d += 1
print(ans)

ans=set()
treeslist = [(i,j) for i in range(len(mapp)) for j in range(len(mapp)) if mapp[i][j]=='#']
trees = set(treeslist)
for i in range(len(trees)):
    i1, j1 = trees[i]
    for j in range(i+1, len(trees)):
        i2, j2 = trees[j]
        dx = i2-i1
        dy = j2-j1
        if (i2+dy, j2-dx) in trees and (i1+dy, j1-dx) in trees:
            ans.add(tuple(sorted(((i1,j1), (i2,j2), (i2+dy, j2-dx), (i1+dy, j1-dx)))))
        if (i2-dy, j2+dx) in trees and (i1-dy, j1+dx) in trees:
            ans.add(tuple(sorted(((i1,j1), (i2,j2), (i2-dy, j2+dx), (i1-dy, j1+dx)))))
print(len(ans))
