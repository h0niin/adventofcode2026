seed = "rbpvndfg"
start = 1626
length = 16

leng = start+length
n = 1
s = seed+seed[0]
while len(s) < leng:
    s+=s[n+n:n-1:-1]
#    print(s)
    n+=1
print(s[start-1:start-1+length])

start += 100000000000000

'''
new pos : old pos
n=3 -> ab-cde-acb : abcdeacb-edc
e -> 5:9 => 5 = 3+3 - (9 - 8)
d -> 4:10 => old = n+n - (new - prv_ln)
c -> 3:11 = > 3 = 3+3 - (11 - 8 )

n+n : last pos of what we copied previously
(new-prvlen) : offset inside appended block ; subtract bcs was appended in reverse
'''

def oldposfindr(newpos):
    n = 1
    ln = len(seed)

    # reach block containing newpos -> (n,ln)
    while ln < newpos:
        ln += n
        n += 1
    n -= 1

    # keep finding oldpos backward
    pos = newpos
    while n > 0:
        prv_ln = ln - n

        if pos > prv_ln:
            pos = 2 * n - (pos - prv_ln)

        ln = prv_ln
        n -= 1

    return pos-1

pwd = ""
for i in range(length):
    newpos = start+i
    pwd += seed[oldposfindr(newpos)]
print(pwd)
