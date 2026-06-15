from pycharm.线性表 import Seq_List

MAX = 20
class Seq_List:
    def __init__(self):
        self.lst = [None] * MAX
        self.size = 0

    def create(self):
        n = int(input("请输入线性表长度: "))
        if n > MAX:
            print(f"输入长度超过最大容量{MAX}，请重新输入")
        for i in range(n):
            val = int(input(f"请输入第{i + 1}个元素的值: "))
            self.lst[i] = val
        self.size = n
        print("线性表创建成功")

    def show(self):
        for i in range(self.size):
            print(self.lst[i], end=" ")
        print()

    # def locate(self, x):
    #     for i in range(self.size):
    #         if self.lst[i] == x:
    #             return i + 1
    #     return 0
    #
    # def insert(self, pos, value):
    #     if self.size >= MAX:
    #         print("线性表已满，无法插入")
    #         return False
    #
    #     if pos < 1 or pos > self.size + 1:
    #         print("插入位置无效")
    #         return False
    #
    #     for i in range(self.size, pos - 1, -1):
    #         self.lst[i] = self.lst[i - 1]
    #
    #     self.lst[pos - 1] = value
    #     self.size += 1
    #     return True
    #
    # def delete(self, pos):
    #     """删除指定位置的元素"""
    #     if pos < 1 or pos > self.size:
    #         print("删除位置无效")
    #         return None
    #     deleted_value = self.lst[pos - 1]
    #     for i in range(pos - 1, self.size - 1):
    #         self.lst[i] = self.lst[i + 1]
    #
    #     self.size -= 1
    #     return deleted_value

lis1 = Seq_List ()
lis1.create()
lis1.show()
