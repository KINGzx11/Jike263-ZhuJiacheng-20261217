import math
def isit(k):
    for i in range(2,int(math.sqrt(k)+1)):
        if k%i==0:
            return False
    if k==1 :
        return False
    return True
n = int(input())

for i in range(1,n):
    if isit(i) and n%i==0 and isit(n/i):
        print(int(n/i))
        exit()