class Node:
    def __init__(self):
        self.data = 0
        self.nextx = None

class Link_List:
    def __init__(self):
        self.head = Node()
        self.head.nextx =None
    def create (self):
        n = int(input("请输入数据数量"))
        q = self.head
        for i in range(n):
            p=Node()
            p.data =input("数据值")
            p.nextx = None
            q.nextx =p
            q = p

    def show (self):
        s =self.head.nextx
        while (s!=None):
            print(s.data,end="\t")
            s =s.nextx
    def delete (self,p):
        # p.nextx = p.nextx.nextx
        m = p.nextx
        p.nextx =m.nextx


    def inst (self,p,x):
        m = Node()
        m.data=x
        m.nextx = p.nextx
        p.nextx=m


link=Link_List()
link.create()
link.show()
# link.show(p.nextx)
link.delete(link.head.nextx)
print()
link.show()
link.inst(link.head.nextx,99)
print()
link.show()