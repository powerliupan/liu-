# 直接验证矛盾点+真话条件
suspects = ['a','b','c','d']
for thief in suspects:
# a和b必须真，c和d一真一假
    a_true = (thief != 'a')  # a说自己不是小偷（真）
    b_true = (thief == 'c')  # b说c是小偷（真）
    c_d_diff = (thief == 'd') != (thief != 'd')  # c和d一真一假
    if a_true and b_true and c_d_diff:
        print(f"小偷是：{thief}")
        break