import heapq

class N:
    f=g=float('inf');p=h=0

R,C=9,10
d=[(0,1),(0,-1),(1,0),(-1,0),(1,1),(1,-1),(-1,1),(-1,-1)]

def a(r,c,t,g):
    if not(0<=r<R and 0<=c<C) or g[r][c]==0:return 0
    return (r==t[0] and c==t[1])

def h(r,c,t):
    return ((r-t[0])**2+(c-t[1])**2)**.5

def p(m,t):
    print("Path: ",end="")
    r,c=t
    while not(m[r][c].p==r and m[r][c].h==c):print(f"({r},{c})",end="->")
    print(f"({r},{c})")

def astar(g,s,t):
    if not(0<=s[0]<R and 0<=s[1]<C and g[s[0]][s[1]]):
        print("Invalid");return
    v=[[0]*C for _ in range(R)]
    m=[[N()for _ in range(C)]for _ in range(R)]
    m[s[0]][s[1]].f=m[s[0]][s[1]].g=0
    m[s[0]][s[1]].p,m[s[0]][s[1]].h=s
    q=[(0,s[0],s[1])]
    while q:
        _,r,c=heapq.heappop(q)
        if v[r][c]:continue
        v[r][c]=1
        for dr,dc in d:
            nr,nc=r+dr,c+dc
            if 0<=nr<R and 0<=nc<C and g[nr][nc] and not v[nr][nc]:
                if a(nr,nc,t,g):
                    m[nr][nc].p,m[nr][nc].h=r,c
                    print("Found!");p(m,t);return
                ng=m[r][c].g+1
                nh=h(nr,nc,t)
                nf=ng+nh
                if m[nr][nc].f>nf:
                    heapq.heappush(q,(nf,nr,nc))
                    m[nr][nc].f,m[nr][nc].g=nf,ng
                    m[nr][nc].p,m[nr][nc].h=r,c
    print("No path")

g=[[1,0,1,1,1,1,0,1,1,1],[1,1,1,0,1,1,1,0,1,1],[1,1,1,0,1,1,0,1,0,1],[0,0,1,0,1,0,0,0,0,1],[1,1,1,0,1,1,1,0,1,0],[1,0,1,1,1,1,0,1,0,0],[1,0,0,0,0,1,0,0,0,1],[1,0,1,1,1,1,0,1,1,1],[1,1,1,0,0,0,1,0,0,1]]
astar(g,[8,0],[0,0])