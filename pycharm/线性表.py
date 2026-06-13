class Seq_List:
    def __init__(self):
        self.lst = []
        self.length = 0

    def create(self, lsts):
        print('创建一个线性表格')
        self.lst = lsts
        self.length = len(lsts)

    def show(self):
        print('线性表内容',self.lst)

    def lenx(self):
        le = len(self.lst)
        print("求表格长度",le)
        return le

    def locate(self,x):
        print("求x所在位置")
        if x in self.lst:
            pos =self.lst.index(x) +1
            print(f"元素{x}所在位置为{pos}")
            return pos
    def getx(self, pos):
        print("返回指定位置pos的元素")
        if pos < 1 or pos > len(self.lst):
            print("位置无效")
            return None
        return self.lst[pos - 1]

    def inst(self,pos,x):
        print("在pos前插入元素x")
        if pos < 1 or pos > len(self.lst):
            print("位置无效")
            return
        removed = self.lst.pop(pos -1)
        self.length -= 1
        print(f"删除的元素是{removed}")

    def delt1(self, pos):
        print("删除指定位置pos的元素")
        if pos < 1 or pos > len(self.lst):
            print("位置无效")
            return
        removed = self.lst.pop(pos - 1)
        self.length -= 1
        print(f"删除的元素是：{removed}")

    def delt2(self,x):
        print("删除元素x")
        if x in self.lst:
            self.lst.remove(x)
            self.length -= 1
            print(f"元素{x}已删除")
        else:
            print(f"元素{x}不存在")


lsts = [11, 22, 33, 44, 55, 66, 77, 88]
seqlst = Seq_List()
seqlst.create(lsts)
seqlst.show()
seqlst.lenx()
seqlst.locate(33)
print("位置3的元素是：", seqlst.getx(3))
seqlst.inst(3, 99)
seqlst.show()
seqlst.delt1(4)
seqlst.show()
seqlst.delt2(55)
seqlst.show()
