class Node:
    def __init__(self,data=0):
        self.data = data
        self.nextx = None

class Link_List:
    def __init__(self):
        self.head = Node()
        self.head.nextx =None
    def create (self):
        n = int(input("请输入数据数量"))
        for i in range(n):
            val = input("数据值")
            p = Node(val)
            p.nextx = self.head.nextx
            self.head.nextx = p

    def show (self):
        s =self.head.nextx
        while (s!=None):
            print(s.data,end="\t")
            s =s.nextx

    def getPos (self,p):
        location = 1
        lst_head = self.head.nextx
        while lst_head :
            if location is p:
                return location
            lst_head =lst_head.nextx
            lst_head += 1
        return -1
    def getX(self,i):
        if i < 1:
            return None
        lst_head = 1
        location = 1
        while lst_head and location <i:
            lst_head =lst_head.nextx
            location +=1
        return  location.data if location else None
    def add(self,x):
        new_node =Node(x)
        location =self.head
        while location.nextx:
            location =location.nextx
        location.nextx = new_node

    def inst2 (self,p,x):
        new_node =Node(x)
        locaton = self.head
        while locaton.nextx and locaton.nextx is not p:
            locaton =locaton.nextx

        if locaton.nextx is p:
            new_node.nextx =p
            locaton.nextx =new_node

    def getSize(self):
        count = 0
        location =self.head.nextx
        while location:
            count =+1
            location =location.nextx
        return count

    def delt2(self,p):
        if not p:
            return
        location = self.head

        while location.nextx and location.nextx is not p:
            location =location.nextx
        if location.nextx is p:
            location.nextx = p.nextx

    def delt3 (self,x):
        location =self.head
        while location.nextx and location.nextx!= x:
            location =location.nextx
        if location.nextx:
            location.nextx = not location.nextx.nextx




link=Link_List()
link.create()
print()
link.show()
print()
first_node = link.head.nextx
print()
link.add(10086)
print()
link.show()
print()
link.inst2(first_node,10001)
print()
link.delt2(first_node)
print()
link.show()
link.delt3(10086)
print()
link.show()
