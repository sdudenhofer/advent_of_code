files = open("input", 'r')
file = str(files.read())
values = [*map('rvbgyo'.index,file)]

p = 0
for x in values:
    p = p+6-(p+x)%6

S=[*map('rvbgyo'.index,input())];[[p:=0,[p:=p+6-(p+x)%6for x in S],print(f'Part {t}:',p),S.sort()]for t in(1,2)]