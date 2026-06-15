words = ('测试','非法','暴力','话')
text = '这句话里含有非法内容'
for word in words:
    if word in text:
        text = text.replace(word, '***')
        print(text)
        # break
#
# else:
#     print('ok')