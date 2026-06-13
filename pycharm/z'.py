MAX = 10  # 栈的最大容量

class Seq_Stack:
    def __init__(self):
        """初始化空栈"""
        self.stack = [None] * MAX
        self.top = -1          # top指向栈顶元素索引，-1表示空栈

    def is_empty(self):
        """判断栈是否为空"""
        return self.top == -1

    def is_full(self):
        """判断栈是否已满"""
        return self.top == MAX - 1

    def push(self, value):
        """入栈操作"""
        if self.is_full():
            print("栈已满，无法入栈！")
            return False
        self.top += 1
        self.stack[self.top] = value
        return True

    def pop(self):
        """出栈操作，返回栈顶元素并删除"""
        if self.is_empty():
            print("栈为空，无法出栈！")
            return None
        value = self.stack[self.top]
        self.top -= 1
        return value

    def peek(self):
        """查看栈顶元素（不删除）"""
        if self.is_empty():
            print("栈为空，无栈顶元素！")
            return None
        return self.stack[self.top]

    def create(self):
        """从键盘输入创建栈（覆盖原有内容）"""
        n = int(input("请输入元素的个数（不超过{}）：".format(MAX)))
        if n > MAX:
            print("元素个数超过栈容量，将只接收前{}个。".format(MAX))
            n = MAX
        self.top = -1  # 清空原栈
        for i in range(n):
            elem = input("请输入第{}个元素：".format(i+1))
            self.push(elem)   # 复用push方法

    def display(self):
        """从栈底到栈顶打印所有元素"""
        if self.is_empty():
            print("栈为空")
        else:
            print("当前栈中元素（从栈底到栈顶）：", end=" ")
            for i in range(self.top + 1):
                print(self.stack[i], end=" ")
            print()

# 简单的测试演示
if __name__ == "__main__":
    s = Seq_Stack()

    # 使用 create 方法初始化栈
    s.create()
    s.display()

    # 测试入栈
    print("\n--- 测试入栈 ---")
    s.push("新元素1")
    s.push("新元素2")
    s.display()

    # 测试出栈
    print("\n--- 测试出栈 ---")
    popped = s.pop()
    print("出栈元素：", popped)
    s.display()

    # 测试查看栈顶
    print("\n--- 查看栈顶 ---")
    top_val = s.peek()
    print("当前栈顶元素：", top_val)

    # 测试判空与判满
    print("\n--- 状态检查 ---")
    print("栈是否为空：", s.is_empty())
    print("栈是否已满：", s.is_full())