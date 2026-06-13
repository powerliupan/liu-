x=input("数值:")
x=int(x)
if 0<= x<=2:
    print("素数")
else  :
    for i in range(2,x):
        if x%i==0:
            i=i+1
            print("非质数")
            break
    else:
            print("素数")
