def A(x, a):
    if x == 0:
        return a
    else:
        return x*10 + a
def starA(x, a):
    return x*a
def octt(x):
    return int(oct(x)[2:])
def divA(x, a):
    return x//a
def subst(x, a, b):
    return int(str(x).replace(str(a), str(b)))
def bksp(x):
    return x//10

def press(btn, x):
    
    if "bksp" in btn:
        y= bksp(x)
    elif "->" in btn:
        y= subst(x, int(btn[1]), int(btn[4]))
    elif '/' in btn:
        y= divA(x, int(btn[2]))
    elif "oct" in btn:
        y= octt(x)
    elif '*' in btn:
        y= starA(x, int(btn[2]))
    elif '_' in btn:
        y= x
    else:
        y= A(x, int(btn[1]))
    if y >9999:
        return x
    else:
        return y

inp = open('input.txt').read()
btns = inp.split()

#btns = '''[9] [*9] [/2] [1->9] [oct] [bksp]'''.split()

def solve():
    sett = set()
    presses=['_', '_', '_']
    for i in range(len(btns)+1):
        if i == len(btns):
            presses[0]='_'
        elif len(btns[i]) != 3 and "0->" not in btns[i]:
            continue
        else:
            presses[0] = btns[i]
        for j in range(len(btns)+1):
            if j == len(btns):
                presses[1] = '_'
            else:
                presses[1]= btns[j]
            for k in range(len(btns)+1):
                if k == len(btns):
                    presses[2] = '_'
                else:
                    presses[2]=btns[k]

                x=0
                for btn in presses:
                    x = press(btn, x)
                sett.add(x)
                #for i in presses:
                    #print(i, end=' ') 
                #print()
    print(f"part1: {sum(sett)}")



sett = set()
import sys; sys.setrecursionlimit(6767)
def solver(x):
    if x in sett:
        return
    sett.add(x)
    for btn in btns:
        solver(press(btn, x))
       
solve()
solver(0)
print(f"part2: {sum(sett)}")
