class SeqList:
    """顺序表（动态数组）"""
    def __init__(self, capacity=10):
        """
        初始化顺序表
        :param capacity: 初始容量，默认为10
        """
        self.capacity = capacity          # 总容量
        self.data = [None] * capacity     # 底层数组
        self.length = 0                   # 当前元素个数

    def is_empty(self):
        """判断顺序表是否为空"""
        return self.length == 0

    def is_full(self):
        """判断顺序表是否已满"""
        return self.length == self.capacity

    def _resize(self):
        """扩容：容量翻倍"""
        self.capacity *= 2
        new_data = [None] * self.capacity
        for i in range(self.length):
            new_data[i] = self.data[i]
        self.data = new_data

    def append(self, value):
        """在表尾添加元素"""
        if self.is_full():
            self._resize()
        self.data[self.length] = value
        self.length += 1

    def insert(self, index, value):
        """
        在指定位置插入元素
        :param index: 插入位置（0 <= index <= length）
        :param value: 插入的值
        """
        if index < 0 or index > self.length:
            raise IndexError("索引超出范围")
        if self.is_full():
            self._resize()
        # 将 index 及之后的元素后移
        for i in range(self.length, index, -1):
            self.data[i] = self.data[i - 1]
        self.data[index] = value
        self.length += 1

    def delete(self, index):
        """
        删除指定位置的元素
        :param index: 删除位置（0 <= index < length）
        :return: 被删除的元素
        """
        if index < 0 or index >= self.length:
            raise IndexError("索引超出范围")
        deleted_value = self.data[index]
        # 将 index 之后的元素前移
        for i in range(index, self.length - 1):
            self.data[i] = self.data[i + 1]
        self.length -= 1
        # 可选：缩容（当长度小于容量的1/4且容量大于默认值时）
        if self.length < self.capacity // 4 and self.capacity > 10:
            self.capacity //= 2
            self.data = self.data[:self.capacity]
        return deleted_value

    def get(self, index):
        """获取指定位置的元素"""
        if index < 0 or index >= self.length:
            raise IndexError("索引超出范围")
        return self.data[index]

    def set(self, index, value):
        """修改指定位置的元素"""
        if index < 0 or index >= self.length:
            raise IndexError("索引超出范围")
        self.data[index] = value

    def find(self, value):
        """
        查找第一个等于 value 的元素位置
        :return: 索引，如果未找到则返回 -1
        """
        for i in range(self.length):
            if self.data[i] == value:
                return i
        return -1

    def show(self):
        """打印顺序表所有元素"""
        print("SeqList:", [self.data[i] for i in range(self.length)])

    def __len__(self):
        return self.length

    def __str__(self):
        return str([self.data[i] for i in range(self.length)])


# 测试示例
if __name__ == "__main__":
    sl = SeqList(5)          # 初始容量为5
    # 添加元素
    for i in range(1, 6):
        sl.append(i * 10)    # 10,20,30,40,50
    sl.show()                # [10,20,30,40,50]

    # 插入元素
    sl.insert(2, 99)         # 在索引2处插入99
    sl.show()                # [10,20,99,30,40,50]

    # 删除元素
    deleted = sl.delete(3)   # 删除索引3（值为30）
    print(f"删除的元素: {deleted}")
    sl.show()                # [10,20,99,40,50]

    # 查找元素
    idx = sl.find(99)
    print(f"99 的位置: {idx}")   # 2

    # 修改元素
    sl.set(1, 888)
    sl.show()                # [10,888,99,40,50]

    # 获取元素
    print(f"索引0的值: {sl.get(0)}")  # 10

    # 长度
    print(f"顺序表长度: {len(sl)}")   # 5