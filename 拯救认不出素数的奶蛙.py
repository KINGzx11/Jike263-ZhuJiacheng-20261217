# 奶蛙数学真拉跨，分不清谁是素数！！！请你写函数woshi_naiwa(start,end),帮它筛选出
# [start,end]中所有的素数，并以列表的形式输出所有结果。
# 定义完该函数后，可选择100~200间的范围进行测试。
import math
thlis = []
def isit(k):
    for i in range(2,int(math.sqrt(k)+1)):
        if k%i==0:
            return False
    if k==1 :
        return False
    return True
def woshi_naiwa(start,end):
    for i in range(start,end+1):
        if(isit(i)):
            thlis.append(i)
            
if __name__ == "__main__":
    s = int(input("输入起始数字"))
    if s<1 : 
        print("素数不能为非自然数")
        exit()
    e = int(input("输入终止数字"))
    if e<1 :
        print("素数不能为非自然数")
        exit()

    if e<s:
        print("请输入有效的的区间")
        exit()
    woshi_naiwa(s,e)
    print(thlis)

