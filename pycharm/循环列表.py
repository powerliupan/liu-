class Node:
    def __init__(self):
        self.data = 0
        self.nextx =None

class Circle_Link:
    def __init__(self):
        self.head =Node()
        self.head.nextx =self.head
    def create(self,n):
        q = self.head
        for i in range(n):
            p = Node()
            p.data = (i+1)*10
            q.nextx =self.head
            q = p
    def show(self):
        print("__--------------------------------------------__")
        s = self.head.nextx
        while s!=self.head:
            print(s.data,end="/t")
            s = s.nextx
    def create2(self):


