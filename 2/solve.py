def solve(s):
    cur = 0
    for i in range(len(s)):
        cur += patt.find(s[i], cur%6+1) - cur%6
    print(cur)

s  = input()
patt = "roygbvroygbv"

# part1
solve(s)

# part2
pat = "rvbgyo"
ss = sorted(s, key=pat.index)
solve(ss)
