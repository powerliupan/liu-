# for x in ['a','b','c','d']:
#     if(x!='a')+(x=='d')+(x=='c')+(x!='d')==3:
#         print('小偷是：',x)
#
# 定义嫌疑人列表
suspects = ['a', 'b', 'c', 'd']


def check_thief(thief):
    """
    验证指定嫌疑人是否符合"3真1假"条件
    :param thief: 假设的小偷（'a','b','c','d'）
    :return: 符合条件返回True，否则返回False
    """
    # 转换为布尔值（True表示是小偷）
    a_is_thief = (thief == 'a')
    b_is_thief = (thief == 'b')
    c_is_thief = (thief == 'c')
    d_is_thief = (thief == 'd')

    # 计算每个人陈述的真假（True=真，False=假）
    a_statement = not a_is_thief  # a说"我不是小偷"
    b_statement = c_is_thief  # b说"c是小偷"
    c_statement = d_is_thief  # c说"d是小偷"
    d_statement = not d_is_thief  # d说"c在冤枉人"（即d不是小偷）

    # 统计真话数量
    true_count = sum([a_statement, b_statement, c_statement, d_statement])
    return true_count == 3  # 符合3真1假


# 遍历所有嫌疑人，找到符合条件的小偷
for suspect in suspects:
    if check_thief(suspect):
        print(f"小偷是：{suspect}")
        # 验证并输出每个人的陈述真假
        a_is_thief = (suspect == 'a')
        print(f"a说'我不是小偷'：{'真' if not a_is_thief else '假'}")
        print(f"b说'c是小偷'：{'真' if (suspect == 'c') else '假'}")
        print(f"c说'd是小偷'：{'真' if (suspect == 'd') else '假'}")
        print(f"d说'c在冤枉人'：{'真' if not (suspect == 'd') else '假'}")
        break