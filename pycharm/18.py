MAX= 20
class Seq_List:
    def __init__(self):
        self.lst =[None] *MAX
        self.size = 0

    def create(self):
        n =int(input("线性表长度"))
        if n>MAX :
            print("线性过长")
        else:
            for i in range(0,n,1):
                self.lst[i] = int(input("线性表"))
            self.size = n
            print("创建成功")

    def sort(self):
        if self.size < 1:
            return
        for i in range(self.size-1):
            for j in range(self.size-1-i):
                if self.lst[j] < self.lst[j+1]:
                    self.lst[j],self.lst[j+1] = self.lst[j+1],self.lst[j]

    def show(self):
        self.sort()
        for i in range(0,self.size,1):
            print(self.lst[i])
        print()



    def locate(self, x: object):
        for i in range(self.size):
            if x == self.lst[i]:
                print(i+1)
        return print("无")

    def add(self, x):
        if self.size == MAX:
            print("线性表满了，不能插入了!!!")
        else:
            self.lst[self.size] = x
            self.size= self.size + 1

    def insert1(self,pos,x):
        if self.size == MAX:
            print("线性表满了，不能插入了!!!")
        else:
            for i in range(self.size - 1, pos - 2, -1):
                self.lst[i + 1] = self.lst[i]
            self.lst[pos - 1] = x
            self.size = self.size + 1

    def insert2(self,x):
        for i in range(0,self.size,1):
            if i >=self.size-1:
                break
        print("i=",i)
        if i>=self.size-1:
            self.add(x)
        else:
             self.insert1(i+1,x)


    def delt1(self, pos):
        if self.size == 0:
            print("线性表为空，不能删除了！！")
        else:
            for i in range(pos, self.size, 1):
                self.lst[i - 1] = self.lst[i]
            self.seze= self.seze - 1


    def delt2(self, x):
        r = self.locate(x)
        if r == 0:
            print("没有这个元素，不能删除")
        else:
            self.delt1(r)


#交换位置2.1
    def reverse(self):
        i = 0
        j = self.size-1
        while i<j:
            self.lst[i],self.lst[j] =self.lst[j],self.lst[i]
            i += 1
            j -= 1

#连续删除2.2
    def Deletek(self,i,k):
        assert i >=0 and k >=1 and i+k >=1 and i+k <=self.size
        for j in range(self.size - k,self.size):
            self.lst[j] = None
        self.seze-=1



lis1 = Seq_List()
lis1.create()
lis1.sort()
lis1.show()
poss =lis1.locate(22)
lis1.insert1(3,5)


