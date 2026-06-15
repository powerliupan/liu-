class StudentManage:
    total_students = 0  # 类属性：统计学生总数

    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self._scores = {}  # 私有属性：存储各科成绩
        StudentManage.total_students += 1  # 每创建一个实例就加1

    def add_score(self, subject, score):
        if not isinstance(score, int) or score < 0 or score > 100:
            print("成绩无效")
            return
        self._scores[subject] = score

    def calc_average(self):
        if not self._scores:
            return 0
        total = sum(self._scores.values())
        count = len(self._scores)
        return total / count


# 示例使用
if __name__ == "__main__":
    # 创建学生对象
    stu1 = StudentManage("张三", "2024001")
    stu2 = StudentManage("李四", "2024002")

    # 添加成绩
    stu1.add_score("数学", 95)
    stu1.add_score("语文", 88)
    stu1.add_score("英语", 92)

    stu2.add_score("数学", 70)
    stu2.add_score("语文", 65)

    # 输出结果
    print(f"{stu1.name} 平均分: {stu1.calc_average():.2f}")
    print(f"{stu2.name} 平均分: {stu2.calc_average():.2f}")
    print(f"总共创建了 {StudentManage.total_students} 名学生")