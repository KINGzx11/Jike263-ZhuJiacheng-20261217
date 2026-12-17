class Volunteer:
    def __init__(self, name, service_time):
        
        self.name = name # 志愿者姓名
        self.__service_time = service_time # 私有属性：服务时长
    def add_time (self,val):
            self.__service_time+=val
    def get_time(self):#留一个 get time返回数值方便拓展维护
            return int(self.__service_time)
    def print_time(self):
         print(f"{self.name}完成了{self.get_time()}")
    def rest(self):
        self.add_time(10)
        time = self.get_time()
        print(f"{self.name} 志愿服务结束 现有时长{time}")
    def work(self, task):
        print(f"{self.name} 开始完成志愿任务！")
    def help_other (self,other):
        print(f"{self.name}向{other.name}提供了帮助")
        #帮助一次加十个小时
        self.add_time(10)
    
    

    
class XiaoHong(Volunteer):

    def __init__(self, name, service_time,task):
        super().__init__(name,service_time)            # 先让父类初始化 name
        self.task = task
    def work(self, task):
        print(f"{self.name} 整理书架，分类图书！")
    def help_other(self,other,task):
         print(f"{self.name}帮助了{other.name}做{task}")
    def team_work(self,other):
         print(f"{self.name}帮助了{other.name}")
         self.print_time()
               
class XiaoLan(Volunteer):
    def __init__(self, name, service_time,task):
            super().__init__(name,service_time)            # 先让父类初始化 name
            self.task = task
    def work(self, task):
        print(f"{self.name} 引导来访同学，指路答疑！")
    def help_other(self,other):
             print(f"{self.name}帮助了{other.name}做{other.task}")
    def team_work(self,other):
             print(f"{self.name}帮助了{other.name}完成 {other.task}")
             self.print_time()



# 1.相比来说有高复用性、易维护性和良好的扩展性，使软件开发更高效、模块化且易于团队协作。
# 2 属性有 name service_time 
# 方法有 work
# 3.

red = XiaoHong("小红",50,"引导志愿志愿服务")
blue = XiaoLan("小蓝",60,"小蓝帮助了小红做图书整理志愿服务")
red.rest()
blue.rest()
red.team_work(blue)
blue.team_work(red)
