Ddict = {'apple':6.5 ,'banala': 4,'orange': 5.8}
user = input( "请输入商品名")
if user in Ddict:
    kilo = input('购买数')
    c = Ddict[user]
    print( c * float(kilo))
else:
    print("输入正确的商品名称")