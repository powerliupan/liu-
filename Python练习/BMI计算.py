sg, tz = map(float,input("输入身高(cm)体重(kg)").split())
BMI = tz /sg**2 *10000
while 0<BMI<100 :
    print(BMI)
    if BMI <18.5:
        print("体重过轻	可能伴有营养不良、免疫力下降、骨质疏松等风险。")
    if 18.5<= BMI <25:
        print("健康体重（正常范围）	与最低健康风险相关的理想体重范围。")
    if 25<= BMI <30:
        print("超重	健康风险开始增加，可能发展为肥胖。")
    if BMI >=30:
        print("肥胖	显著增加患心脏病、II型糖尿病、高血压、特定癌症等疾病的风险。")
    break

else:
    print("请输入正确数据")










