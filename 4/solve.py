def solve(ss):
  ans = 0
  for i in range(len(ss)):
      if '?' not in ss[i]:
          j = 0
          while j < len(ss[i]) and (ss[i][:j] * len(ss[i]))[:len(ss[i])] != ss[i]:
              j += 1
          #print(ss[i], ss[i][:j], j)
          ans += j
      else:
          for j in range(len(ss[i])):
              ag = True  
              for k in range(j + 1):
                  shud_be_eql = set()
                  for l in range(k, len(ss[i]), j + 1):
                      if ss[i][l] != '?':
                          shud_be_eql.add(ss[i][l])
                  #print(shud_be_eql, end=' ')
                  if len(shud_be_eql) > 1:
                      ag = False
                      break
              if ag:
                  ans += j + 1
                  #   print(ss[i], j + 1)
                  break
  print(ans)

print('part1')
ss=open('input.txt').read().split('\n')
solve(ss)
    
print('part2')
ss=[open('input.txt').read().replace('\n', '')]
solve(ss)
