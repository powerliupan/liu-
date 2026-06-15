#1
s ='148\t,659\t,789\n,1346\n,125\n,333\n,5668\n,889\t,6565\n,125\t ,586\n'
# s ='148,124'
with open('data.txt','w') as fp:#写入
    lines =fp.write(s)
with open('data.txt', 'r') as fp:#读取
    lines = fp.readlines()
data = []
for line in lines:
    line = line.replace('\t', ',').replace('(', ',').replace(')', ',')#统一分隔
    parts = line.split(',')
    for part in parts:
        part = part.strip()
        if part:
            try:
                data.append(int(part))
            except ValueError:
                if not part.isspace():
                    print(f"警告: 跳过 '{part}'，无法转换为整数")
data.sort(reverse=True)
with open('data_asc.txt', 'w') as fp:
    for num in data:
        fp.write(str(num) + '\t')
print(f"处理完成！共找到 {len(data)} 个整数。")
print(f"排序结果已写入 data_asc.txt")
print("排序结果:", data[:])