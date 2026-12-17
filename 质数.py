from 拯救认不出素数的奶蛙 import isit

n = int(input())

for i in range(1,n):
    if isit(i) and n%i==0 and isit(n/i):
        print(int(n/i))
        exit()