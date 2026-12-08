lines = open('input.txt').read().splitlines()

def solve(line):
    if "at" in line:
#        print(line)
        loc = line.split()[3]
        x, y = map(int, loc.split(','))
        return x, y
    elif "from" in line:
#        print(line)
        loc = line.split()[2]
        dx, dy = map(int, loc.split(','))
        _from = line.split()[4]
        from_line = ""
#        print(f"TO FIND: {_from}", end=' -> ')
        for lin in lines:
            if lin.split()[0] == _from:
                from_line = lin
                break
#        print(f"FOUND: {from_line}")
        from_loc = solve(from_line)
        x, y = from_loc[0] + dx, from_loc[1] + dy
        return x, y
    elif "between" in line:
#        print(line)
        A, B = line.split()[3], line.split()[5]
        A_line, B_line = "", ""
#        print(f"TO FIND: {A}, {B}", end=' -> ')
        for lin in lines:
            if lin.split()[0] == A:
                A_line = lin
                break
        for lin in lines:
            if lin.split()[0] == B:
                B_line = lin
                break
#        print(f"FOUND: {A_line}, {B_line}")
        A, B = solve(A_line), solve(B_line)
        x, y = (A[0]+B[0])//2, (A[1]+B[1])//2
        return x, y

def findr(shovel):
    shovel_line = ""
    for line in lines:
        if line.split()[0] == shovel:
            shovel_line = line
            break
    x, y = solve(shovel_line)
    print(f"{x},{y}")

findr("SHOVEL")

import numpy as np
import pandas as pd

def eqn(line):
    match line.split():
        case a,_,_,c: #a is at c
            return {"rhs":eval(c), a:1} # a=(x,y)
        case a,_,c,_,b: #a is c from b
            return {"rhs":eval(c), a:1, b:-1} # a-b=(x,y) <= a=b+(x,y)
        case a,_,_,b,_,d: #a is between b and d
            return {"rhs":(0,0), a:2, b:-1, d:-1} # 2a-b-d=0 <= a=(b+d)/2
eqns = []
for line in lines:
    eqns.append(eqn(line))
A = pd.DataFrame(eqns).fillna(0)
B = np.array(A.pop("rhs").tolist())
# AX=B
X = np.linalg.lstsq(A, B)[0]
# A:[[coeff]] ; X:[coods of points] ; B:[given coods/offsets]
vars = list(A.columns) # points: SHOVEL, X, ...
x, y = map(int, X[vars.index("X")])

print(f"{x},{y}")
